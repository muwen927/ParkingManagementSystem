package com.parking.ui;

import com.parking.entity.VehicleRecord;
import com.parking.service.RecordService;
import com.parking.util.DateUtil;

import javax.swing.BorderFactory;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.table.DefaultTableModel;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.FlowLayout;
import java.awt.Font;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import java.util.List;

/**
 * 进出记录查询面板：按车牌、状态、日期范围组合查询。
 */
public class QueryPanel extends JPanel {

    private static final String[] COLUMNS =
            {"车牌号", "车位号", "车主", "车辆类型", "入场时间", "出场时间", "费用/元", "支付方式", "状态"};

    private final RecordService recordService = new RecordService();
    private final DefaultTableModel model = new DefaultTableModel(COLUMNS, 0) {
        @Override
        public boolean isCellEditable(int row, int column) {
            return false;
        }
    };
    private final JTable table = new JTable(model);
    private final JTextField plateField = UiUtil.field(10);
    private final JComboBox<String> statusBox = new JComboBox<>(new String[]{"全部", "在场", "已出场"});
    private final JTextField startField = UiUtil.field(10);
    private final JTextField endField = UiUtil.field(10);
    private final JLabel countLabel = new JLabel();

    public QueryPanel(MainFrame frame) {
        buildUi();
        doQuery();
    }

    private void buildUi() {
        setLayout(new BorderLayout(0, 12));
        setBackground(UiUtil.BG);
        setBorder(BorderFactory.createEmptyBorder(20, 30, 20, 30));

        JLabel heading = new JLabel("进出记录查询");
        heading.setFont(new Font("Microsoft YaHei", Font.BOLD, 20));
        heading.setForeground(UiUtil.THEME_DARK);
        add(heading, BorderLayout.NORTH);

        // 查询条件区
        JPanel filter = new JPanel(new GridBagLayout());
        filter.setBackground(Color.WHITE);
        filter.setBorder(BorderFactory.createCompoundBorder(
                BorderFactory.createLineBorder(new Color(220, 226, 235)),
                BorderFactory.createEmptyBorder(12, 20, 12, 20)));
        GridBagConstraints gc = new GridBagConstraints();
        gc.insets = new Insets(6, 8, 6, 8);
        gc.fill = GridBagConstraints.HORIZONTAL;

        int x = 0;
        gc.gridx = x++; gc.gridy = 0;
        filter.add(new JLabel("车牌号："), gc);
        gc.gridx = x++;
        filter.add(plateField, gc);
        gc.gridx = x++;
        filter.add(new JLabel("状态："), gc);
        gc.gridx = x++;
        filter.add(statusBox, gc);
        gc.gridx = x++;
        filter.add(new JLabel("开始日期："), gc);
        gc.gridx = x++;
        filter.add(startField, gc);
        gc.gridx = x++;
        filter.add(new JLabel("结束日期："), gc);
        gc.gridx = x++;
        filter.add(endField, gc);
        gc.gridx = x;
        JButton queryBtn = UiUtil.primaryButton("查  询");
        JButton resetBtn = new JButton("重  置");
        JPanel btnBox = new JPanel(new FlowLayout(FlowLayout.LEFT, 8, 0));
        btnBox.setOpaque(false);
        btnBox.add(queryBtn);
        btnBox.add(resetBtn);
        filter.add(btnBox, gc);

        JPanel north = new JPanel(new BorderLayout());
        north.setOpaque(false);
        north.add(filter, BorderLayout.NORTH);
        countLabel.setForeground(Color.DARK_GRAY);
        north.add(countLabel, BorderLayout.SOUTH);
        add(north, BorderLayout.NORTH);

        // 结果表格
        table.setRowHeight(28);
        table.setGridColor(new Color(225, 228, 233));
        JScrollPane scroll = new JScrollPane(table);
        scroll.setBorder(BorderFactory.createLineBorder(new Color(220, 226, 235)));
        add(scroll, BorderLayout.CENTER);

        startField.setText(DateUtil.DAY.format(java.time.LocalDate.now().minusDays(7)));
        endField.setText(DateUtil.DAY.format(java.time.LocalDate.now()));

        queryBtn.addActionListener(e -> doQuery());
        resetBtn.addActionListener(e -> {
            plateField.setText("");
            statusBox.setSelectedIndex(0);
            startField.setText("");
            endField.setText("");
            doQuery();
        });
    }

    /** 执行组合查询并刷新表格 */
    private void doQuery() {
        List<VehicleRecord> list = recordService.query(
                plateField.getText(),
                "全部".equals(String.valueOf(statusBox.getSelectedItem()))
                        ? null : String.valueOf(statusBox.getSelectedItem()),
                startField.getText().trim(),
                endField.getText().trim());
        model.setRowCount(0);
        for (VehicleRecord r : list) {
            model.addRow(new Object[]{
                    r.getPlateNo(), r.getSpaceNo(), r.getDriverName(), r.getVehicleType(),
                    DateUtil.format(r.getInTime()), DateUtil.format(r.getOutTime()),
                    r.getFee() == null ? "" : r.getFee().toPlainString(),
                    r.getPayMethod() == null ? "" : r.getPayMethod(), r.getStatus()});
        }
        countLabel.setText("  共查询到 " + list.size() + " 条记录");
    }
}
