package com.parking.entity;

import java.math.BigDecimal;

/** 收费标准实体 */
public class FeeRule {

    private Integer id;
    private String vehicleType;
    private BigDecimal firstHour;
    private BigDecimal perHour;
    private BigDecimal dailyCap;

    public FeeRule() {
    }

    public FeeRule(String vehicleType, BigDecimal firstHour, BigDecimal perHour, BigDecimal dailyCap) {
        this.vehicleType = vehicleType;
        this.firstHour = firstHour;
        this.perHour = perHour;
        this.dailyCap = dailyCap;
    }

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }
    public String getVehicleType() { return vehicleType; }
    public void setVehicleType(String vehicleType) { this.vehicleType = vehicleType; }
    public BigDecimal getFirstHour() { return firstHour; }
    public void setFirstHour(BigDecimal firstHour) { this.firstHour = firstHour; }
    public BigDecimal getPerHour() { return perHour; }
    public void setPerHour(BigDecimal perHour) { this.perHour = perHour; }
    public BigDecimal getDailyCap() { return dailyCap; }
    public void setDailyCap(BigDecimal dailyCap) { this.dailyCap = dailyCap; }
}
