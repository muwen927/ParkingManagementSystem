package com.parking.ui;

import com.parking.entity.ParkingSpace;
import com.parking.entity.SysUser;
import com.parking.service.RecordService;
import com.parking.service.SpaceService;

import javax.swing.BorderFactory;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JTabbedPane;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.util.Map;

/**
 * 系统主窗体：选项卡容器 + 状态栏。
 */
public class MainFrame extends JFrame {

    private final SysUser currentUser;
    private final RecordService recordService = new RecordService();
    private final SpaceService spaceService = new SpaceService();
    private final JLabel statusLabel = new JLabel();
    private final JTabbedPane tabs = new JTabbedPane(JTabbedPane.TOP);
    private EntryPanel entryPanel;
    private ExitPanel exitPanel;

    public MainFrame(SysUser user) {
        this.currentUser = user;
        setTitle("停车管理系统 — 当前用户：" + user.getRealName() + "（" + user.getRole() + "）");
        setSize(1080, 720);
        setLocationRelativeTo(null);
        setDefaultCloseOperation(JFrame.DO_NOTHING_ON_CLOSE);
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                exitSystem();
            }
        });
        buildUi();
        refreshStatus();
    }

    private void buildUi() {
        // 顶部标题栏
        JPanel header = new JPanel(new BorderLayout());
        header.setBackground(UiUtil.THEME);
        header.setPreferredSize(new Dimension(1080, 58));
        JLabel title = new JLabel("  停车管理系统");
        title.setFont(new Font("Microsoft YaHei", Font.BOLD, 22));
        title.setForeground(Color.WHITE);
        header.add(title, BorderLayout.WEST);

        JPanel userBox = new JPanel(new FlowLayout(FlowLayout.RIGHT, 10, 12));
        userBox.setOpaque(false);
        userBox.add(new JLabel("操作员：" + currentUser.getRealName() + "  "));
        JLabel exit = new JLabel("退出系统");
        exit.setForeground(Color.WHITE);
        exit.setCursor(new java.awt.Cursor(java.awt.Cursor.HAND_CURSOR));
        exit.addMouseListener(new java.awt.event.MouseAdapter() {
            @Override
            public void mouseClicked(java.awt.event.MouseEvent e) {
                exitSystem();
            }
        });
        userBox.add(exit);
        header.add(userBox, BorderLayout.EAST);
        add(header, BorderLayout.NORTH);

        // 中部选项卡
        entryPanel = new EntryPanel(this);
        exitPanel = new ExitPanel(this);
        tabs.addTab("车辆进场", entryPanel);
        tabs.addTab("车辆出场", exitPanel);
        tabs.addTab("车位管理", new SpacePanel(this));
        tabs.addTab("记录查询", new QueryPanel(this));
        tabs.addTab("收入统计", new StatsPanel(this));
        add(tabs, BorderLayout.CENTER);

        // 底部状态栏
        JPanel statusBar = new JPanel(new BorderLayout());
        statusBar.setBackground(new Color(236, 240, 245));
        statusBar.setBorder(BorderFactory.createEmptyBorder(6, 12, 6, 12));
        statusBar.add(statusLabel, BorderLayout.WEST);
        JLabel copy = new JLabel("Java 程序设计课程设计 · 侯宇建小组");
        copy.setForeground(Color.GRAY);
        statusBar.add(copy, BorderLayout.EAST);
        add(statusBar, BorderLayout.SOUTH);
    }

    /** 切换到指定选项卡（供截图工具使用） */
    public void selectTab(int index) {
        tabs.setSelectedIndex(index);
    }

    /** 获取进场面板 */
    public EntryPanel getEntryPanel() {
        return entryPanel;
    }

    /** 获取出场面板 */
    public ExitPanel getExitPanel() {
        return exitPanel;
    }

    /** 刷新底部状态栏（在场车辆、车位占用情况） */
    public void refreshStatus() {
        int inParking = recordService.inParkingCount();
        Map<String, Integer> stat = spaceService.statistics();
        statusLabel.setText(String.format("在场车辆：%d 辆     空闲车位：%d 个     占用车位：%d 个     禁用车位：%d 个",
                inParking, stat.get(ParkingSpace.FREE), stat.get(ParkingSpace.BUSY),
                stat.get(ParkingSpace.DISABLED)));
    }

    /** 退出系统 */
    private void exitSystem() {
        int choice = JOptionPane.showConfirmDialog(this, "确定要退出停车管理系统吗？",
                "退出确认", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE);
        if (choice == JOptionPane.YES_OPTION) {
            System.exit(0);
        }
    }
}
