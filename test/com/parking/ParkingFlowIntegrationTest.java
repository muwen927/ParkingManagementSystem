package com.parking;

import com.parking.dao.VehicleRecordDao;
import com.parking.entity.ParkingSpace;
import com.parking.entity.VehicleRecord;
import com.parking.service.RecordService;
import com.parking.service.SpaceService;
import com.parking.util.DBUtil;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

import java.sql.Connection;
import java.sql.Statement;
import java.time.LocalDateTime;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

/**
 * 进出场集成测试：验证“进场登记 → 重复进场拦截 → 出场结算 → 车位释放”。
 * 直接操作真实数据库，测试结束后清理测试数据。
 */
class ParkingFlowIntegrationTest {

    private static final String TEST_PLATE = "陕AT0001";

    private final RecordService recordService = new RecordService();
    private final SpaceService spaceService = new SpaceService();
    private String usedSpaceNo;

    @AfterEach
    void cleanUp() throws Exception {
        Connection conn = DBUtil.getConnection();
        try (Statement st = conn.createStatement()) {
            st.executeUpdate("DELETE FROM vehicle_record WHERE plate_no = '" + TEST_PLATE + "'");
        } finally {
            DBUtil.close(null, null, conn);
        }
        // 保证测试占用的车位被释放
        if (usedSpaceNo != null) {
            spaceService.list(ParkingSpace.BUSY).stream()
                    .filter(s -> usedSpaceNo.equals(s.getSpaceNo()))
                    .forEach(s -> {
                        s.setStatus(ParkingSpace.FREE);
                        spaceService.update(s);
                    });
            usedSpaceNo = null;
        }
    }

    @Test
    void 进场到出场完整流程() {
        // 1. 选择一个空闲车位进场
        ParkingSpace free = spaceService.list(ParkingSpace.FREE).get(0);
        usedSpaceNo = free.getSpaceNo();
        String error = recordService.entry(TEST_PLATE, "集成测试", "13000000000",
                "小型车", free.getSpaceNo(), LocalDateTime.now().minusMinutes(30));
        assertNull(error, "进场应当成功：" + error);

        // 2. 在场记录可被查询到，车位变为占用
        VehicleRecordDao dao = new VehicleRecordDao();
        VehicleRecord active = dao.findActiveByPlate(TEST_PLATE);
        assertNotNull(active, "应当能查询到在场记录");
        assertTrue(spaceService.list(ParkingSpace.BUSY).stream()
                .anyMatch(s -> s.getSpaceNo().equals(free.getSpaceNo())), "进场后车位应变为占用");

        // 3. 重复进场被拦截
        String dupError = recordService.entry(TEST_PLATE, "重复", "13000000000",
                "小型车", free.getSpaceNo(), LocalDateTime.now());
        assertNotNull(dupError, "重复进场应当被拦截");
        assertTrue(dupError.contains("重复"), "错误原因应提示重复入场");

        // 4. 出场结算：30 分钟按首小时计 3 元，车位释放
        String exitError = recordService.confirmExit(TEST_PLATE, "微信");
        assertNull(exitError, "出场结算应当成功：" + exitError);
        assertNull(dao.findActiveByPlate(TEST_PLATE), "出场后不应再有在场记录");
        assertTrue(spaceService.list(ParkingSpace.FREE).stream()
                .anyMatch(s -> s.getSpaceNo().equals(free.getSpaceNo())), "出场后车位应释放为空闲");
    }

    @Test
    void 车牌格式错误时进场失败() {
        String error = recordService.entry("错误车牌", "测试", "13000000000",
                "小型车", "A-01", LocalDateTime.now());
        assertNotNull(error);
        assertTrue(error.contains("车牌号格式"));
    }
}
