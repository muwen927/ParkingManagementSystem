package com.parking.entity;

import java.time.LocalDateTime;

/** 系统用户实体 */
public class SysUser {

    private Integer id;
    private String username;
    private String password;
    private String realName;
    private String role;
    private LocalDateTime createTime;

    public SysUser() {
    }

    public SysUser(Integer id, String username, String password, String realName, String role) {
        this.id = id;
        this.username = username;
        this.password = password;
        this.realName = realName;
        this.role = role;
    }

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }
    public String getUsername() { return username; }
    public void setUsername(String username) { this.username = username; }
    public String getPassword() { return password; }
    public void setPassword(String password) { this.password = password; }
    public String getRealName() { return realName; }
    public void setRealName(String realName) { this.realName = realName; }
    public String getRole() { return role; }
    public void setRole(String role) { this.role = role; }
    public LocalDateTime getCreateTime() { return createTime; }
    public void setCreateTime(LocalDateTime createTime) { this.createTime = createTime; }

    @Override
    public String toString() {
        return realName + "(" + role + ")";
    }
}
