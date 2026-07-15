const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle } = require('docx');

function heading1(text) {
    return new Paragraph({
        spacing: { before: 300, after: 200 },
        border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: "1F3864", space: 4 } },
        children: [new TextRun({ text, bold: true, size: 28, font: "Arial", color: "1F3864" })]
    });
}

function heading2(text) {
    return new Paragraph({
        spacing: { before: 200, after: 100 },
        children: [new TextRun({ text, bold: true, size: 24, font: "Arial", color: "2E5090" })]
    });
}

function normalPara(text) {
    return new Paragraph({
        spacing: { after: 80, line: 360 },
        children: [new TextRun({ text, size: 21, font: "Arial" })]
    });
}

function bulletPara(text) {
    return new Paragraph({
        spacing: { after: 60, line: 340 },
        indent: { left: 400, hanging: 200 },
        children: [new TextRun({ text: "•  ", size: 21, font: "Arial" }), new TextRun({ text, size: 21, font: "Arial" })]
    });
}

function infoRow(label, value) {
    return new Paragraph({
        spacing: { after: 60 },
        children: [
            new TextRun({ text: label, bold: true, size: 21, font: "Arial", color: "333333" }),
            new TextRun({ text: value, size: 21, font: "Arial" })
        ]
    });
}

function createEnglishDoc() {
    const children = [];

    // Title
    children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 60 },
        children: [new TextRun({ text: "LILITH WANG", bold: true, size: 40, font: "Arial", color: "1F3864" })]
    }));
    children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 200 },
        children: [new TextRun({ text: "RÉSUMÉ", bold: true, size: 28, font: "Arial", color: "666666" })]
    }));

    // Contact Info
    children.push(heading1("Contact Information"));
    children.push(infoRow("Name: ", "Xiaohua Wang (Lilith Wang)"));
    children.push(infoRow("Location: ", "Zhongshan, Guangdong, China — Open to PRD commuting & remote work"));
    children.push(infoRow("Phone: ", "18923305383"));
    children.push(infoRow("Email: ", "2492785278@qq.com"));
    children.push(infoRow("Target Roles: ", "Supply Chain PM, ERP Digital Implementation Consultant, AI Automation Business Advisor, Global Supply Chain Planner"));

    // Professional Summary
    children.push(heading1("Professional Summary"));
    children.push(normalPara("20+ years of end-to-end supply chain experience in foreign-invested electronics manufacturing, covering process engineering, production management, procurement, and cross-border global logistics. Proven track record of independently delivering digital transformation projects: led Lingxing ERP replenishment module full-process migration with 10K+ business data records; built Power Query automated data models for MRP reporting, achieving 12x efficiency gains; optimized cross-border logistics routes, reducing total logistics costs by 15% and platform stock-out rates by 10%; managed emergency mold transfer project after supplier bankruptcy, ensuring on-time delivery of $2M worth of finished goods."));
    children.push(normalPara("Proficient in full-cycle ERP implementation, data migration, and live operations for SAP, D365, Kingdee, and Lingxing. MOS Advanced certified with expertise in data automation. Deeply skilled in AI digital tools including Stable Diffusion and ComfyUI, building supply-chain-specific AI workflows for inventory and planning automation. Combines traditional supply chain expertise with ERP implementation, data automation, and AI digital capabilities to independently manage digital transformation, process reengineering, and emergency projects end-to-end."));

    // Education
    children.push(heading1("Education"));
    children.push(bulletPara("Self-study Bachelor's Degree — Shenzhen University"));
    children.push(bulletPara("Associate Degree — Hubei University"));
    children.push(bulletPara("Language: English — daily business communication"));

    // Core Strengths
    children.push(heading1("Core Strengths"));

    children.push(heading2("End-to-End Supply Chain Management"));
    children.push(normalPara("20 years of hands-on experience in electronics manufacturing. Proficient in MRP material planning, PCBA production scheduling, supplier lifecycle management, inventory control, and Amazon/Walmart cross-border global logistics. Led logistics route optimization, achieving 15% cost reduction and 10% stock-out rate decrease. Executed emergency mold transfer project, avoiding $2M delivery loss."));

    children.push(heading2("Multi-ERP Full-Cycle Implementation"));
    children.push(normalPara("Full responsibility for SAP, D365, Kingdee, and Lingxing ERP implementation — from requirements gathering and process reengineering to system configuration, historical data migration, employee training, and live operations. Single project covering 100+ operators and 100K+ business documents, connecting procurement-production-inventory-logistics data to eliminate information silos."));

    children.push(heading2("Data Automation for Cost Efficiency"));
    children.push(normalPara("Built multi-source Excel automated cleaning and consolidation models using Power Query, compressing 20-report manual processing from 1 full day to 2 hours, reducing human calculation errors, and supporting rapid demand forecasting and material decisions."));

    children.push(heading2("Large Team Management"));
    children.push(normalPara("Managed a 300-person production workshop and a 20-person procurement team. Established standardized supplier evaluation and production workflow systems. Coordinated human resources, production capacity, and materials across departments efficiently."));

    children.push(heading2("AI Digital Competitiveness"));
    children.push(normalPara("Proficient in ComfyUI, Stable Diffusion, and Trae platform. Independently built AI automation workflows tailored to procurement, warehousing, and material planning scenarios, using AI tools to optimize repetitive traditional supply chain work and drive digital upgrade."));

    children.push(heading2("Full-Cycle Project & Risk Management"));
    children.push(normalPara("Independently managed ERP go-live, report digitalization, logistics optimization, supplier emergency mold transfer, and other special projects. Covering requirements, scheduling, cost, risk, and acceptance. Skilled in emergency response to supply chain risks."));

    // Professional Skills
    children.push(heading1("Professional Skills"));

    children.push(heading2("Supply Chain Operations"));
    children.push(normalPara("MRP Material Requirements Planning, PCBA Production Capacity Scheduling, Amazon/Walmart Cross-Border Global Logistics, Supplier Lifecycle Management, Procurement Cost Negotiation, Inventory Control, Demand Forecasting, Production Line Process Optimization, Supply Chain Risk Emergency Response"));

    children.push(heading2("Digital & Management Tools"));
    children.push(normalPara("Full-Cycle Project Management, Power Query Data Modeling, Automated Report Development, MOS Advanced Office Suite, Data Visualization, Basic Web Development, Cross-Department Collaboration, Team Management, ERP Implementation & Operations (SAP/D365/Kingdee/Lingxing)"));

    children.push(heading2("AI Automation Technology"));
    children.push(normalPara("Stable Diffusion AI Image Generation, ComfyUI Visual Workflow Building, Trae Platform, Prompt Engineering, Supply Chain AI Automation Process Design, AI Office Smart Solution Implementation"));

    // Work Experience
    children.push(heading1("Work Experience"));

    children.push(heading2("Global Supply Chain Planner | Shenzhen Meihong Litong Co., Ltd. | Aug 2025 – Jun 2026"));
    children.push(bulletPara("Managed global supply chain planning and international logistics for cross-border e-commerce (Amazon & Walmart), balancing inventory levels to prevent stock-outs and excess inventory"));
    children.push(bulletPara("Redesigned international logistics routes and transportation plans, reducing total logistics costs by 15% and platform stock-out rates by 10%"));
    children.push(bulletPara("Led Lingxing ERP replenishment module implementation and company-wide system migration, transferring 10K+ historical material and order records, training 20 business users"));
    children.push(bulletPara("Built global production-demand forecasting system, dynamically adjusting domestic and overseas stocking rhythms to reduce obsolete inventory and improve capital turnover"));

    children.push(heading2("Senior Procurement Manager | Zhongshan Ouke Electronics Co., Ltd. | Jun 2006 – Jul 2025"));
    children.push(bulletPara("Developed company-wide procurement strategy, managed a 20-person procurement team, established standardized supplier tiered evaluation and risk control systems"));
    children.push(bulletPara("Continuously optimized procurement unit prices and material delivery lead times, significantly reducing production line downtime risks"));
    children.push(bulletPara("Deeply participated in SAP and D365 procurement module configuration and business process optimization, driving online standardization of RFQ, ordering, and reconciliation workflows"));
    children.push(bulletPara("Led annual supplier price negotiations and alternative risk material development, building a tiered supplier resource database and emergency backup resources"));

    children.push(heading2("Production Supervisor | Zhongshan Ouke Electronics Co., Ltd. | Jan 2003 – May 2006"));
    children.push(bulletPara("Managed workshop capacity planning and daily PCBA production scheduling, leading a 300+ production team"));
    children.push(bulletPara("Restructured production line workstation layout and workflows, improving overall workshop output and product yield"));
    children.push(bulletPara("Collaborated with engineering and quality departments on NPI and production line process improvements, standardizing mass production quality control"));

    children.push(heading2("Process Engineer | Zhongshan Ouke Electronics Co., Ltd. | Mar 2002 – Dec 2002"));
    children.push(bulletPara("Responsible for product process design and on-site technical support, quickly resolving production process anomalies"));
    children.push(bulletPara("Followed up on NPI mass production projects, implementing process optimization improvements"));

    children.push(heading2("Process Engineer | Xieyu Electronics (Zhongshan) Co., Ltd. | Apr 1999 – Mar 2002"));
    children.push(bulletPara("Managed NPI trial runs and mass production introductions, implementing process improvement plans"));
    children.push(bulletPara("Created standardized work instructions and QC inspection drawings, standardizing workshop production and inspection standards"));

    // Key Projects
    children.push(heading1("Key Projects"));

    children.push(heading2("Project 1: MRP Material Requirements Report Automation"));
    children.push(normalPara("Challenge: Business required extracting 20 separate Excel reports from multiple systems — manual merging, cleaning, and calculation took 1 full working day with high error rates, causing delayed material planning responses."));
    children.push(normalPara("Solution: Built an automated data cleaning, consolidation, and calculation model using Power Query, unifying business logic to enable one-click report refresh."));
    children.push(normalPara("Result: Report generation time reduced to under 2 hours, achieving 12x efficiency improvement, significantly improving data accuracy and supporting rapid demand forecasting and material procurement decisions."));
    children.push(normalPara("Skills: Multi-source heterogeneous data integration, Power Query modeling, demand forecasting analysis, data visualization reporting."));

    children.push(heading2("Project 2: Multi-ERP System Implementation & Digital Migration"));
    children.push(normalPara("Systems: SAP, D365, Kingdee, Lingxing ERP"));
    children.push(normalPara("Scope: Full-cycle responsibility for business requirements gathering, offline process reengineering, system parameter configuration, historical data migration, user training, and post-go-live support."));
    children.push(normalPara("Scale: 100+ internal operators per project, migrating 100K+ material, order, and inventory business documents."));
    children.push(normalPara("Value: Standardized enterprise digital management, connected procurement-production-inventory-logistics data chains, eliminated information silos, and achieved unified online business control."));

    children.push(heading2("Project 3: Emergency Mold Transfer — 100+ Plastic Molds After Supplier Bankruptcy"));
    children.push(normalPara("System: SAP"));
    children.push(normalPara("Scope: Developed complete transfer and alternative production plan for 100+ plastic molds based on finished goods shipment schedule, MRP material requirements, and existing mold status. Coordinated procurement, production, and engineering resources."));
    children.push(normalPara("Scale: 100+ plastic molds, associated finished goods order value of $2M USD."));
    children.push(normalPara("Result: Ensured on-time delivery of $2M worth of orders with zero customer claims. Simultaneously optimized mold layout and production scheduling, improved supplier risk contingency plans, and enhanced long-term supply chain resilience."));

    // Certifications
    children.push(heading1("Certifications & Expertise"));
    children.push(bulletPara("MOS Microsoft Office Advanced Certification — Excel advanced functions, pivot tables, batch automation"));
    children.push(bulletPara("Full-Cycle Project Management — Digital transformation, ERP go-live, supply chain emergency projects"));
    children.push(bulletPara("AI Automation Implementation — Independent ComfyUI workflow building for procurement, warehousing, and material planning"));
    children.push(bulletPara("End-to-End Supply Chain Management — R&D process, production, procurement, cross-border logistics"));
    children.push(bulletPara("ERP Implementation Specialist — Multi-system implementation across manufacturing and cross-border e-commerce"));

    // Job Intention
    children.push(heading1("Job Intention"));
    children.push(normalPara("Target Positions: Supply Chain Project Manager, ERP Digital Implementation Consultant, Supply Chain Digital Advisor, AI Automation Business Advisor, Global Supply Chain Planning Manager"));
    children.push(normalPara("Preferred Location: Zhongshan, Pearl River Delta cities; remote work available"));
    children.push(normalPara("Availability: Immediate"));

    return new Document({
        styles: {
            default: { document: { run: { font: "Arial", size: 21 } } }
        },
        sections: [{ children }]
    });
}

async function main() {
    const doc = createEnglishDoc();
    const buffer = await Packer.toBuffer(doc);
    fs.writeFileSync("Lilith_Wang_Resume_EN.docx", buffer);
    console.log("✅ English resume created: Lilith_Wang_Resume_EN.docx");
}

main().catch(console.error);