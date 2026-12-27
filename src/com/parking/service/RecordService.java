package com.parking.service;

import com.parking.dao.FeeRuleDao;
import com.parking.dao.ParkingSpaceDao;
import com.parking.dao.VehicleRecordDao;
import com.parking.entity.FeeRule;
import com.parking.entity.ParkingSpace;
import com.parking.entity.VehicleRecord;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

/**
 * 车辆进出业务类：进场登记、出场计费结算、记录查询与统计。
 */
public class RecordService {

    private final VehicleRecordDao recordDao = new VehicleRecordDao();
    private final ParkingSpaceDao spaceDao = new ParkingSpaceDao();
    private final FeeRuleDao feeRuleDao = new FeeRuleDao();

    /**
     * 进场登记。
     *
     * @return null 表示成功，否则返回错误原因
     */
    public String entry(String plateNo, String driverName, String phone,
                        String vehicleType, String spaceNo, LocalDateTime inTime) {
        String plate = PlateNoValidator.normalize(plateNo);
        if (plate == null) {
            return "车牌号格式不正确，如：陕A12345";
        }
        if (recordDao.findActiveByPlate(plate) != null) {
            return "车辆 " + plate + " 尚未出场，不能重复入场";
        }
        ParkingSpace space = spaceDao.findBySpaceNo(spaceNo);
        if (space == null) {
            return "车位 " + spaceNo + " 不存在";
        }
        if (!ParkingSpace.FREE.equals(space.getStatus())) {
            return "车位 " + spaceNo + " 当前不可用";
        }

        VehicleRecord record = new VehicleRecord();
        record.setPlateNo(plate);
        record.setSpaceNo(spaceNo);
        record.setDriverName(driverName);
        record.setPhone(phone);
        record.setVehicleType(vehicleType);
        record.setInTime(inTime == null ? LocalDateTime.now() : inTime);
        record.setStatus(VehicleRecord.IN_PARKING);
        if (recordDao.insert(record) <= 0) {
            return "入场记录保存失败";
        }
        space.setStatus(ParkingSpace.BUSY);
        spaceDao.update(space);
        return null;
    }

    /**
     * 查询出场车辆并预览费用（不落库）。
     *
     * @return 在场记录，未找到返回 null
     */
    public VehicleRecord previewExit(String plateNo) {
        String plate = PlateNoValidator.normalize(plateNo);
        if (plate == null) {
            return null;
        }
        VehicleRecord record = recordDao.findActiveByPlate(plate);
        if (record == null) {
            return null;
        }
        FeeRule rule = feeRuleDao.findByVehicleType(record.getVehicleType());
        BigDecimal fee = FeeCalculator.calculate(record.getInTime(), LocalDateTime.now(), rule);
        record.setFee(fee);
        return record;
    }

    /**
     * 出场结算：计算费用、写入记录并释放车位（事务）。
     *
     * @return null 表示成功，否则返回错误原因
     */
    public String confirmExit(String plateNo, String payMethod) {
        VehicleRecord record = previewExit(plateNo);
        if (record == null) {
            return "未找到该车辆的在场记录";
        }
        record.setOutTime(LocalDateTime.now());
        record.setPayMethod(payMethod);
        if (!recordDao.checkout(record, record.getSpaceNo())) {
            return "出场结算失败，请重试";
        }
        return null;
    }

    /** 多条件查询进出记录 */
    public List<VehicleRecord> query(String plateNo, String status, String startDate, String endDate) {
        return recordDao.query(plateNo, status, startDate, endDate);
    }

    /** 当日收入 */
    public BigDecimal todayIncome(LocalDateTime day) {
        String date = day.toLocalDate().toString();
        return recordDao.sumIncome(date, date);
    }

    /** 本月收入 */
    public BigDecimal monthIncome(LocalDateTime day) {
        String start = day.toLocalDate().withDayOfMonth(1).toString();
        String end = day.toLocalDate().withDayOfMonth(day.toLocalDate().lengthOfMonth()).toString();
        return recordDao.sumIncome(start, end);
    }

    /** 在场车辆数 */
    public int inParkingCount() {
        return recordDao.countInParking();
    }
}
