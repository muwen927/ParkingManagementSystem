package com.parking.ui;

import com.parking.entity.ParkingSpace;
import com.parking.service.RecordService;
import com.parking.service.SpaceService;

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
import java.util.List;

/**
 * 车辆进场登记面板。
 */
public class EntryPanel extends JPanel {

    private final MainFrame mainFrame;
    private final RecordService recordService = new RecordService();
    private final SpaceService spaceService = new SpaceService();

    private final JTextField plateField = UiUtil.field(14);
    private final JTextField driverField = UiUtil.field(14);
    private final JTextField phoneField = UiUtil.field(14);
    private final JComboBox<String> typeBox = new JComboBox<>(new String[]{"小型车", "大型车"});
    private final JComboBox<String> spaceBox = new JComboBox<>();
    private final JTextField timeField = UiUtil.field(14);
    private final JLabel tipLabel = UiUtil.tip("提示：车牌号格式为“省份简称+字母+5~6位序号”，如 陕A12345");

    public EntryPanel(MainFrame frame) {
        this.mainFrame = frame;
        buildUi();
        refreshSpaces();
        resetForm();
    }

    private void buildUi() {
        setLayout(new BorderLayout());
        setBackground(UiUtil.BG);
        setBorder(BorderFactory.createEmptyBorder(20, 30, 20, 30));

        JLabel heading = new JLabel("车辆进场登记");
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

        addRow(form, gc, 0, "车牌号 *：", plateField);
        addRow(form, gc, 1, "车主姓名：", driverField);
        addRow(form, gc, 2, "联系电话：", phoneField);
        addRow(form, gc, 3, "车辆类型：", typeBox);
        addRow(form, gc, 4, "停放车位：", spaceBox);
        addRow(form, gc, 5, "入场时间：", timeField);

        JPanel buttons = new JPanel();
        buttons.setBackground(Color.WHITE);
        JButton okBtn = UiUtil.primaryButton("登记入场");
        JButton resetBtn = new JButton("清空重填");
        JButton refreshBtn = new JButton("刷新车位");
        buttons.add(okBtn);
        buttons.add(resetBtn);
        buttons.add(refreshBtn);
        gc.gridx = 1; gc.gridy = 6;
        form.add(buttons, gc);

        gc.gridx = 0; gc.gridy = 7;
        gc.gridwidth = 2;
        form.add(tipLabel, gc);

        add(form, BorderLayout.CENTER);

        okBtn.addActionListener(e -> doEntry());
        resetBtn.addActionListener(e -> resetForm());
        refreshBtn.addActionListener(e -> refreshSpaces());
    }

    private void addRow(JPanel panel, GridBagConstraints gc, int row, String label, java.awt.Component field) {
        gc.gridx = 0; gc.gridy = row; gc.gridwidth = 1;
        panel.add(new JLabel(label), gc);
        gc.gridx = 1;
        panel.add(field, gc);
    }

    /** 载入全部空闲车位到下拉框 */
    private void refreshSpaces() {
        spaceBox.removeAllItems();
        List<ParkingSpace> free = spaceService.list(ParkingSpace.FREE);
        for (ParkingSpace space : free) {
            spaceBox.addItem(space.getSpaceNo() + "（" + space.getSpaceType() + "）");
        }
        if (free.isEmpty()) {
            spaceBox.addItem("暂无空闲车位");
        }
    }

    /** 重置表单 */
    private void resetForm() {
        plateField.setText("");
        driverField.setText("");
        phoneField.setText("");
        typeBox.setSelectedIndex(0);
        timeField.setText(com.parking.util.DateUtil.format(LocalDateTime.now()));
        timeField.setEditable(false);
        tipLabel.setText("提示：车牌号格式为“省份简称+字母+5~6位序号”，如 陕A12345");
        tipLabel.setForeground(new Color(150, 60, 40));
    }

    /** 填入演示数据（供截图工具使用，不提交登记） */
    public void demoFill() {
        plateField.setText("陕A99999");
        driverField.setText("孙晓明");
        phoneField.setText("13991234567");
        typeBox.setSelectedItem("小型车");
        if (spaceBox.getItemCount() > 0 && !String.valueOf(spaceBox.getSelectedItem()).startsWith("暂无")) {
            spaceBox.setSelectedIndex(0);
        }
        timeField.setText(com.parking.util.DateUtil.format(LocalDateTime.now()));
        tipLabel.setText("提示：确认信息无误后点击“登记入场”完成车辆进场登记。");
        tipLabel.setForeground(new Color(40, 110, 60));
    }

    /** 执行进场登记 */
    private void doEntry() {
        String spaceText = String.valueOf(spaceBox.getSelectedItem());
        if (spaceText == null || spaceText.startsWith("暂无")) {
            JOptionPane.showMessageDialog(this, "当前没有空闲车位，请先在“车位管理”中查看！", "提示",
                    JOptionPane.WARNING_MESSAGE);
            return;
        }
        String spaceNo = spaceText.split("（")[0];
        String error = recordService.entry(
                plateField.getText(),
                driverField.getText().trim(),
                phoneField.getText().trim(),
                String.valueOf(typeBox.getSelectedItem()),
                spaceNo,
                LocalDateTime.now());
        if (error != null) {
            tipLabel.setText("登记失败：" + error);
            tipLabel.setForeground(new Color(180, 40, 40));
            JOptionPane.showMessageDialog(this, error, "入场失败", JOptionPane.ERROR_MESSAGE);
            return;
        }
        JOptionPane.showMessageDialog(this,
                "车辆 " + plateField.getText().trim() + " 已入场，分配车位 " + spaceNo + "。",
                "登记成功", JOptionPane.INFORMATION_MESSAGE);
        mainFrame.refreshStatus();
        refreshSpaces();
        resetForm();
    }
}
