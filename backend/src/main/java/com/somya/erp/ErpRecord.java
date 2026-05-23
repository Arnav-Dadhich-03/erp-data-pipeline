package com.somya.erp;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

@Entity
@Table(name = "erp_records")
public class ErpRecord {

    @Id
    @Column(name = "transaction_id")
    private String transactionId;

    @Column(name = "date")
    private String date;

    @Column(name = "vendor_name")
    private String vendorName;

    @Column(name = "material_cost")
    private Double materialCost;

    @Column(name = "labor_hours")
    private Double laborHours;

    @Column(name = "status")
    private String status;

    // Getters and Setters
    public String getTransactionId() { return transactionId; }
    public void setTransactionId(String transactionId) { this.transactionId = transactionId; }

    public String getDate() { return date; }
    public void setDate(String date) { this.date = date; }

    public String getVendorName() { return vendorName; }
    public void setVendorName(String vendorName) { this.vendorName = vendorName; }

    public Double getMaterialCost() { return materialCost; }
    public void setMaterialCost(Double materialCost) { this.materialCost = materialCost; }

    public Double getLaborHours() { return laborHours; }
    public void setLaborHours(Double laborHours) { this.laborHours = laborHours; }

    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
}