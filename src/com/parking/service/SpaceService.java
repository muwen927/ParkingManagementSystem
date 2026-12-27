package com.parking.service;

import com.parking.dao.ParkingSpaceDao;
import com.parking.entity.ParkingSpace;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * 车位业务类：车位的增删改查与状态统计。
 */
public class SpaceService {

    private final ParkingSpaceDao spaceDao = new ParkingSpaceDao();

    /** 按状态查询车位列表 */
    public List<ParkingSpace> list(String status) {
        return spaceDao.findAll(status);
    }

    /**
     * 新增车位。
     *
     * @return null 表示成功，否则返回错误原因
     */
    public String add(ParkingSpace space) {
        String spaceNo = SpaceNoValidator.normalize(space.getSpaceNo());
        if (spaceNo == null) {
            return "车位号格式不正确，应为“区域字母-两位数字”，如 A-01";
        }
        if (space.getArea() == null || space.getArea().trim().isEmpty()) {
            return "所在区域不能为空";
        }
        if (spaceDao.findBySpaceNo(spaceNo) != null) {
            return "车位号 " + spaceNo + " 已存在";
        }
        space.setSpaceNo(spaceNo);
        space.setStatus(ParkingSpace.FREE);
        return spaceDao.insert(space) > 0 ? null : "车位新增失败";
    }

    /**
     * 修改车位。
     *
     * @return null 表示成功，否则返回错误原因
     */
    public String update(ParkingSpace space) {
        if (space.getId() == null) {
            return "请先在列表中选择要修改的车位";
        }
        if (spaceDao.update(space) > 0) {
            return null;
        }
        return "车位修改失败";
    }

    /**
     * 删除车位。
     *
     * @return null 表示成功，否则返回错误原因
     */
    public String delete(ParkingSpace space) {
        if (space.getId() == null) {
            return "请先在列表中选择要删除的车位";
        }
        if (ParkingSpace.BUSY.equals(space.getStatus())) {
            return "车位 " + space.getSpaceNo() + " 正被占用，不能删除";
        }
        return spaceDao.delete(space.getId()) > 0 ? null : "车位删除失败";
    }

    /** 车位状态统计：空闲、占用、禁用数量 */
    public Map<String, Integer> statistics() {
        Map<String, Integer> map = new LinkedHashMap<>();
        map.put(ParkingSpace.FREE, spaceDao.countByStatus(ParkingSpace.FREE));
        map.put(ParkingSpace.BUSY, spaceDao.countByStatus(ParkingSpace.BUSY));
        map.put(ParkingSpace.DISABLED, spaceDao.countByStatus(ParkingSpace.DISABLED));
        return map;
    }
}
