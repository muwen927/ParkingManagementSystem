package com.parking.entity;

/** 车位实体 */
public class ParkingSpace {

    /** 车位状态常量 */
    public static final String FREE = "空闲";
    public static final String BUSY = "占用";
    public static final String DISABLED = "禁用";

    private Integer id;
    private String spaceNo;
    private String area;
    private String spaceType;
    private String status;

    public ParkingSpace() {
    }

    public ParkingSpace(Integer id, String spaceNo, String area, String spaceType, String status) {
        this.id = id;
        this.spaceNo = spaceNo;
        this.area = area;
        this.spaceType = spaceType;
        this.status = status;
    }

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }
    public String getSpaceNo() { return spaceNo; }
    public void setSpaceNo(String spaceNo) { this.spaceNo = spaceNo; }
    public String getArea() { return area; }
    public void setArea(String area) { this.area = area; }
    public String getSpaceType() { return spaceType; }
    public void setSpaceType(String spaceType) { this.spaceType = spaceType; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }

    @Override
    public String toString() {
        return spaceNo + "(" + spaceType + ")";
    }
}
