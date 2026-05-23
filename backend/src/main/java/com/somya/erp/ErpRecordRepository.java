package com.somya.erp;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface ErpRecordRepository extends JpaRepository<ErpRecord, String> {
}