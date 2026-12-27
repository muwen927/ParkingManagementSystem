package com.parking.ui;

import com.parking.entity.VehicleRecord;
import com.parking.service.RecordService;
import com.parking.util.DateUtil;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JLabel;
import javax.swing.JOptionPane;
import javax.swing.JPanel;
import javax.swing.JTextField;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import java.time.LocalDateTime;

/**
 * 车辆出场结算面板：查询在场车辆、预览停车费、确认收费放行。
 */
public class ExitPanel extends JPanel {

    private final MainFrame mainFrame;
    private final RecordService recordService = new RecordService();

    private final JTextField plateField = UiUtil.field(16);
    private final JLabel plateTip = UiUtil.tip("请输入待出场车辆的车牌号后点击“查询在场车辆”");
    private final JLabel infoLabel = new JLabel("尚未查询到在场车辆");
    private final JComboBox<String> payBox = new JComboBox<>(new String[]{"微信", "支付宝", "现金"});
    private final JButton confirmBtn = UiUtil.primaryButton("确认收费出场");

    private VehicleRecord current;

    public ExitPanel(MainFrame frame) {
        this.mainFrame = frame;
        buildUi();
    }

    private void buildUi() {
        setLayout(new BorderLayout());
        setBackground(UiUtil.BG);
        setBorder(BorderFactory.createEmptyBorder(20, 30, 20, 30));

        JLabel heading = new JLabel("车辆出场结算");
        heading.setFont(new Font("Microsoft YaHei", Font.BOLD, 20));
        heading.setForeground(UiUtil.THEME_DARK);
        heading.setBorder(BorderFactory.createEmptyBorder(0, 0, 14, 0));
        add(heading, BorderLayout.NORTH);

        JPanel form = new JPanel(new GridBagLayout());
        form.setBackground(Color.WHITE);
        form.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(new Color(220, 226, 235)),
                BorderFactory.createEmptyBorder(26, 40, 26, 40)));
        GridBagConstraints gc = new GridBagConstraints();
        gc.insets = new Insets(12, 10, 12, 10);
        gc.fill = GridBagConstraints.HORIZONTAL;
        gc.anchor = GridBagConstraints.WEST;

        gc.gridx = 0; gc.gridy = 0;
        form.add(new JLabel("车牌号 *："), gc);
        gc.gridx = 1;
        form.add(plateField, gc);
        gc.gridx = 2;
        JButton searchBtn = new JButton("查询在场车辆");
        form.add(searchBtn, gc);

        gc.gridx = 1; gc.gridy = 1; gc.gridwidth = 2;
        form.add(plateTip, gc);

        infoLabel.setFont(new Font("Microsoft YaHei", Font.PLAIN, 15));
        infoLabel.setVerticalAlignment(JLabel.TOP);
        gc.gridy = 2;
        gc.insets = new Insets(18, 10, 18, 10);
        form.add(infoLabel, gc);

        gc.gridwidth = 1;
        gc.insets = new Insets(12, 10, 12, 10);
        gc.gridx = 0; gc.gridy = 3;
        form.add(new JLabel("支付方式："), gc);
        gc.gridx = 1;
        form.add(payBox, gc);
        gc.gridx = 2;
        confirmBtn.setEnabled(false);
        form.add(confirmBtn, gc);

        add(form, BorderLayout.CENTER);

        searchBtn.addActionListener(e -> doSearch());
        confirmBtn.addActionListener(e -> doConfirm());
    }

    /** 填入车牌并查询预览（供截图工具使用） */
    public void demoPreview(String plate) {
        plateField.setText(plate);
        doSearch();
    }

    /** 查询在场记录并预览费用 */
    private void doSearch() {
        current = recordService.previewExit(plateField.getText());
        if (current == null) {
            infoLabel.setText("未查询到该车牌的在场记录，请确认车牌号是否正确。");
            infoLabel.setForeground(new Color(180, 40, 40));
            confirmBtn.setEnabled(false);
            return;
        }
        long minutes = DateUtil.minutesBetween(current.getInTime(), LocalDateTime.now());
        String duration = (minutes / 60) + " 小时 " + (minutes % 60) + " 分钟";
        infoLabel.setText(String.format(
                "<html><b>车牌号：</b>%s &nbsp;&nbsp; <b>车位：</b>%s &nbsp;&nbsp; <b>类型：</b>%s<br>"
                        + "<b>入场时间：</b>%s &nbsp;&nbsp; <b>已停时长：</b>%s<br>"
                        + "<b style='color:#C0392B'>应付费用：%s 元</b></html>",
                current.getPlateNo(), current.getSpaceNo(), current.getVehicleType(),
                DateUtil.format(current.getInTime()), duration, current.getFee()));
        infoLabel.setForeground(new Color(30, 30, 30));
        confirmBtn.setEnabled(true);
    }

    /** 确认收费并出场 */
    private void doConfirm() {
        if (current == null) {
            return;
        }
        int choice = JOptionPane.showConfirmDialog(this,
                "确认收取停车费 " + current.getFee() + " 元（" + payBox.getSelectedItem()
                        + "）并放行车辆吗？", "出场确认",
                JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE);
        if (choice != JOptionPane.YES_OPTION) {
            return;
        }
        String error = recordService.confirmExit(current.getPlateNo(),
                String.valueOf(payBox.getSelectedItem()));
        if (error != null) {
            JOptionPane.showMessageDialog(this, error, "结算失败", JOptionPane.ERROR_MESSAGE);
            return;
        }
        JOptionPane.showMessageDialog(this,
                "车辆 " + current.getPlateNo() + " 已出场，收取停车费 " + current.getFee() + " 元。",
                "结算成功", JOptionPane.INFORMATION_MESSAGE);
        current = null;
        plateField.setText("");
        infoLabel.setText("尚未查询到在场车辆");
        confirmBtn.setEnabled(false);
        mainFrame.refreshStatus();
    }
}
