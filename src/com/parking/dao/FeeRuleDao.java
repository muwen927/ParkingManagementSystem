package com.parking.dao;

import com.parking.entity.FeeRule;
import com.parking.util.DBUtil;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

/** 收费标准数据访问对象 */
public class FeeRuleDao {

    /** 查询全部收费标准 */
    public List<FeeRule> findAll() {
        String sql = "SELECT id, vehicle_type, first_hour, per_hour, daily_cap FROM fee_rule ORDER BY id";
        List<FeeRule> list = new ArrayList<>();
        Connection conn = null;
        PreparedStatement ps = null;
        ResultSet rs = null;
        try {
            conn = DBUtil.getConnection();
            ps = conn.prepareStatement(sql);
            rs = ps.executeQuery();
            while (rs.next()) {
                FeeRule rule = new FeeRule();
                rule.setId(rs.getInt("id"));
                rule.setVehicleType(rs.getString("vehicle_type"));
                rule.setFirstHour(rs.getBigDecimal("first_hour"));
                rule.setPerHour(rs.getBigDecimal("per_hour"));
                rule.setDailyCap(rs.getBigDecimal("daily_cap"));
                list.add(rule);
            }
        } catch (SQLException e) {
            e.printStackTrace();
        } finally {
            DBUtil.close(rs, ps, conn);
        }
        return list;
    }

    /** 按车辆类型查询收费标准 */
    public FeeRule findByVehicleType(String vehicleType) {
        for (FeeRule rule : findAll()) {
            if (rule.getVehicleType().equals(vehicleType)) {
                return rule;
            }
        }
        return null;
    }
}
