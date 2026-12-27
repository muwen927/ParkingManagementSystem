package com.parking.dao;

import com.parking.entity.VehicleRecord;
import com.parking.util.DBUtil;

import java.math.BigDecimal;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

/** 车辆进出记录数据访问对象 */
public class VehicleRecordDao {

    /** 新增进场记录，返回自动生成的主键 */
    public int insert(VehicleRecord record) {
        String sql = "INSERT INTO vehicle_record (plate_no, space_no, driver_name, phone, vehicle_type, in_time, status) "
                + "VALUES (?, ?, ?, ?, ?, ?, ?)";
        Connection conn = null;
        PreparedStatement ps = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql, PreparedStatement.RETURN_GENERATED_KEYS);
            ps.setString(1, record.getPlateNo());
            ps.setString(2, record.getSpaceNo());
            ps.setString(3, record.getDriverName());
            ps.setString(4, record.getPhone());
            ps.setString(5, record.getVehicleType());
            ps.setTimestamp(6, Timestamp.valueOf(record.getInTime()));
            ps.setString(7, record.getStatus());
            ps.executeUpdate();
            ResultSet keys = ps.getGeneratedKeys();
            if (keys.next()) {
                return keys.getInt(1);
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(null, ps, conn);
        }
        return -1;
    }

    /** 查询某车牌当前在场的记录，没有返回 null */
    public VehicleRecord findActiveByPlate(String plateNo) {
        String sql = "SELECT * FROM vehicle_record WHERE plate_no = ? AND status = '在场' ORDER BY in_time DESC LIMIT 1";
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, plateNo);
            rs = ps.executeQuery();
            if (rs.next()) {
                return wrap(rs);
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(rs, ps, conn);
        }
        return null;
    }

    /**
     * 出场结算：在同一个事务内同时更新车辆记录与车位状态，
     * 保证两表数据的一致性。
     */
    public boolean checkout(VehicleRecord record, String spaceNo) {
        Connection conn = null;
        PreparedStatement psRecord = null;
        PreparedStatement psSpace = null;
        try {
            conn = DBUtil.getConnection();
            conn.setAutoCommit(false);

            String sqlRecord = "UPDATE vehicle_record SET out_time = ?, fee = ?, pay_method = ?, status = '已出场' WHERE id = ?";
            psRecord = conn.prepareStatement(sqlRecord);
            psRecord.setTimestamp(1, Timestamp.valueOf(record.getOutTime()));
            psRecord.setBigDecimal(2, record.getFee());
            psRecord.setString(3, record.getPayMethod());
            psRecord.setInt(4, record.getId());
            psRecord.executeUpdate();

            String sqlSpace = "UPDATE parking_space SET status = '空闲' WHERE space_no = ?";
            psSpace = conn.prepareStatement(sqlSpace);
            psSpace.setString(1, spaceNo);
            psSpace.executeUpdate();

            conn.commit();
            return true;
        } catch (SQLException e) {
            if (conn != null) {
                try {
                    conn.rollback();
                } catch (SQLException ex) {
                    ex.printStackTrace();
                }
            }
            e.printStackTrace();
            return false;
        } finally {
            DBUtil.close(null, psRecord, null);
            DBUtil.close(null, psSpace, conn);
        }
    }

    /** 多条件组合查询：车牌模糊、状态、日期范围（条件均可为空） */
    public List<VehicleRecord> query(String plateNo, String status, String startDate, String endDate) {
        StringBuilder sql = new StringBuilder("SELECT * FROM vehicle_record WHERE 1 = 1");
        List<Object> params = new ArrayList<>();
        if (plateNo != null && !plateNo.trim().isEmpty()) {
            sql.append(" AND plate_no LIKE ?");
            params.add("%" + plateNo.trim() + "%");
        }
        if (status != null && !status.isEmpty()) {
            sql.append(" AND status = ?");
            params.add(status);
        }
        if (startDate != null && !startDate.isEmpty()) {
            sql.append(" AND in_time >= ?");
            params.add(startDate + " 00:00:00");
        }
        if (endDate != null && !endDate.isEmpty()) {
            sql.append(" AND in_time <= ?");
            params.add(endDate + " 23:59:59");
        }
        sql.append(" ORDER BY in_time DESC");

        List<VehicleRecord> list = new ArrayList<>();
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql.toString());
            for (int i = 0; i < params.size(); i++) {
                ps.setObject(i + 1, params.get(i));
            }
            rs = ps.executeQuery();
            while (rs.next()) {
                list.add(wrap(rs));
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(rs, ps, conn);
        }
        return list;
    }

    /** 统计指定日期（含）的停车费收入合计 */
    public BigDecimal sumIncome(String startDate, String endDate) {
        String sql = "SELECT IFNULL(SUM(fee), 0) FROM vehicle_record "
                + "WHERE status = '已出场' AND out_time >= ? AND out_time <= ?";
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, startDate + " 00:00:00");
            ps.setString(2, endDate + " 23:59:59");
            rs = ps.executeQuery();
            if (rs.next()) {
                return rs.getBigDecimal(1);
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(rs, ps, conn);
        }
        return BigDecimal.ZERO;
    }

    /** 统计在场车辆数 */
    public int countInParking() {
        return countByStatus(VehicleRecord.IN_PARKING);
    }

    /** 按状态统计记录数 */
    public int countByStatus(String status) {
        String sql = "SELECT COUNT(*) FROM vehicle_record WHERE status = ?";
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, status);
            rs = ps.executeQuery();
            if (rs.next()) {
                return rs.getInt(1);
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(rs, ps, conn);
        }
        return 0;
    }

    private VehicleRecord wrap(ResultSet rs) throws SQLException {
        VehicleRecord r = new VehicleRecord();
        r.setId(rs.getInt("id"));
        r.setPlateNo(rs.getString("plate_no"));
        r.setSpaceNo(rs.getString("space_no"));
        r.setDriverName(rs.getString("driver_name"));
        r.setPhone(rs.getString("phone"));
        r.setVehicleType(rs.getString("vehicle_type"));
        Timestamp in = rs.getTimestamp("in_time");
        r.setInTime(in == null ? null : in.toLocalDateTime());
        Timestamp out = rs.getTimestamp("out_time");
        r.setOutTime(out == null ? null : out.toLocalDateTime());
        r.setFee(rs.getBigDecimal("fee"));
        r.setPayMethod(rs.getString("pay_method"));
        r.setStatus(rs.getString("status"));
        return r;
    }
}
