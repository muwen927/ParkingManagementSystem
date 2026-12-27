package com.parking.dao;

import com.parking.entity.ParkingSpace;
import com.parking.util.DBUtil;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

/** 车位数据访问对象 */
public class ParkingSpaceDao {

    /** 按状态查询车位，status 为 null 时查询全部 */
    public List<ParkingSpace> findAll(String status) {
        StringBuilder sql = new StringBuilder(
                "SELECT id, space_no, area, space_type, status FROM parking_space");
        if (status != null && !status.isEmpty()) {
            sql.append(" WHERE status = ?");
        }
        sql.append(" ORDER BY space_no");
        List<ParkingSpace> list = new ArrayList<>();
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql.toString());
            if (status != null && !status.isEmpty()) {
                ps.setString(1, status);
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

    /** 按车位号查询唯一车位，不存在返回 null */
    public ParkingSpace findBySpaceNo(String spaceNo) {
        String sql = "SELECT id, space_no, area, space_type, status FROM parking_space WHERE space_no = ?";
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, spaceNo);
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

    /** 统计指定状态的车位数量 */
    public int countByStatus(String status) {
        String sql = "SELECT COUNT(*) FROM parking_space WHERE status = ?";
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

    /** 新增车位 */
    public int insert(ParkingSpace space) {
        String sql = "INSERT INTO parking_space (space_no, area, space_type, status) VALUES (?, ?, ?, ?)";
        Connection conn = null;
        PreparedStatement ps = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, space.getSpaceNo());
            ps.setString(2, space.getArea());
            ps.setString(3, space.getSpaceType());
            ps.setString(4, space.getStatus());
            return ps.executeUpdate();
        } catch (SQLException e) {
            e.printStackTrace();
            return 0;
        } finally {
            DBUtil.close(null, ps, conn);
        }
    }

    /** 修改车位信息 */
    public int update(ParkingSpace space) {
        String sql = "UPDATE parking_space SET area = ?, space_type = ?, status = ? WHERE id = ?";
        Connection conn = null;
        PreparedStatement ps = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setString(1, space.getArea());
            ps.setString(2, space.getSpaceType());
            ps.setString(3, space.getStatus());
            ps.setInt(4, space.getId());
            return ps.executeUpdate();
        } catch (SQLException e) {
            e.printStackTrace();
            return 0;
        } finally {
            DBUtil.close(null, ps, conn);
        }
    }

    /** 删除车位 */
    public int delete(Integer id) {
        String sql = "DELETE FROM parking_space WHERE id = ?";
        Connection conn = null;
        PreparedStatement ps = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            ps.setInt(1, id);
            return ps.executeUpdate();
        } catch (SQLException e) {
            e.printStackTrace();
            return 0;
        } finally {
            DBUtil.close(null, ps, conn);
        }
    }

    private ParkingSpace wrap(ResultSet rs) throws SQLException {
        ParkingSpace space = new ParkingSpace();
        space.setId(rs.getInt("id"));
        space.setSpaceNo(rs.getString("space_no"));
        space.setArea(rs.getString("area"));
        space.setSpaceType(rs.getString("space_type"));
        space.setStatus(rs.getString("status"));
        return space;
    }
}
