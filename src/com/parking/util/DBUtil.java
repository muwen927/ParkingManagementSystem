package com.parking.util;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

/**
 * 数据库工具类：负责加载 MySQL 驱动、获取连接、统一关闭资源。
 */
public final class DBUtil {

    /** MySQL 8.0 驱动类名 */
    private static final String DRIVER = "com.mysql.cj.jdbc.Driver";

    /** 连接地址：协议 + 主机 + 端口 + 数据库 + 连接参数 */
    private static final String URL =
            "jdbc:mysql://localhost:3306/parkingdb"
            + "?useSSL=false"
            + "&serverTimezone=Asia/Shanghai"
            + "&characterEncoding=utf8"
            + "&allowPublicKeyRetrieval=true";

    private static final String USER = "root";
    private static final String PASSWORD = "123456";

    static {
        try {
            Class.forName(DRIVER);
        } catch (ClassNotFoundException e) {
            throw new ExceptionInInitializerError("MySQL 驱动加载失败，请检查 lib 目录下的 jar：" + e.getMessage());
        }
    }

    private DBUtil() {
    }

    /** 获取数据库连接 */
    public static Connection getConnection() throws SQLException {
        return DriverManager.getConnection(URL, USER, PASSWORD);
    }

    /** 按“后开先关”顺序释放资源 */
    public static void close(ResultSet rs, Statement st, Connection conn) {
        if (rs != null) {
            try { rs.close(); } catch (SQLException e) { e.printStackTrace(); }
        }
        if (st != null) {
            try { st.close(); } catch (SQLException e) { e.printStackTrace(); }
        }
        if (conn != null) {
            try { conn.close(); } catch (SQLException e) { e.printStackTrace(); }
        }
    }
}
