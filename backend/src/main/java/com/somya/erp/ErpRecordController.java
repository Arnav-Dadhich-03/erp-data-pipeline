package com.somya.erp;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.PageRequest;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.bind.annotation.CrossOrigin;

import java.util.List;

@RestController
@CrossOrigin(origins = "https://erp-data-pipeline.vercel.app/")
@RequestMapping("/api/records")
public class ErpRecordController {

    @Autowired
    private ErpRecordRepository repository;

    
    @GetMapping
    public List<ErpRecord> getTopRecords() {
        return repository.findAll(PageRequest.of(0, 50)).getContent();
    }

    // A quick endpoint to prove how many records you cleaned and saved
    @GetMapping("/stats")
    public String getDatabaseStats() {
        long total = repository.count();
        return "Total clean records successfully processed and stored: " + total;
    }
}