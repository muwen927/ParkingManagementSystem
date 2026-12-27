package com.parking.service;

import com.parking.dao.SysUserDao;
import com.parking.entity.SysUser;

/**
 * 用户业务类：登录验证。
 */
public class UserService {

    private final SysUserDao userDao = new SysUserDao();

    /**
     * 登录。
     *
     * @return 成功返回用户对象；失败返回 null
     */
    public SysUser login(String username, String password) {
        if (username == null || username.trim().isEmpty()) {
            return null;
        }
        if (password == null || password.isEmpty()) {
            return null;
        }
        return userDao.login(username.trim(), password);
    }
}
