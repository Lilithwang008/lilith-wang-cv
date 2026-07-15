const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Header, Footer, AlignmentType, HeadingLevel, BorderStyle, WidthType,
  ShadingType, PageNumber, PageBreak, LevelFormat
} = require("docx");

// Shared colors
const GOLD = "C9A84C";
const DARK = "1A1A2E";
const GRAY = "555555";
const LIGHT_GRAY = "F5F5F0";
const WHITE = "FFFFFF";

// Shared font
const FONT = "Arial";

// Border helpers
const noBorder = { style: BorderStyle.NONE, size: 0 };
const thinBorder = { style: BorderStyle.SINGLE, size: 1, color: "CCCCCC" };
const thinBorders = { top: thinBorder, bottom: thinBorder, left: thinBorder, right: thinBorder };

// Cell margins
const cellMargins = { top: 60, bottom: 60, left: 100, right: 100 };

// Helper: heading with gold underline
function sectionHeading(text) {
  return new Paragraph({
    spacing: { before: 300, after: 100 },
    children: [
      new TextRun({ text, font: FONT, size: 28, bold: true, color: DARK }),
    ],
    border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: GOLD, space: 4 } },
  });
}

// Helper: sub-heading (for company/role)
function subHeading(text) {
  return new Paragraph({
    spacing: { before: 200, after: 60 },
    children: [
      new TextRun({ text, font: FONT, size: 24, bold: true, color: DARK }),
    ],
  });
}

// Helper: body text
function bodyText(text) {
  return new Paragraph({
    spacing: { before: 40, after: 40 },
    children: [
      new TextRun({ text, font: FONT, size: 21, color: "333333" }),
    ],
  });
}

// Helper: bullet list item
function bulletItem(text) {
  return new Paragraph({
    spacing: { before: 30, after: 30 },
    numbering: { reference: "bullets", level: 0 },
    children: [
      new TextRun({ text, font: FONT, size: 21, color: "333333" }),
    ],
  });
}

// Helper: number list item
function numberItem(text) {
  return new Paragraph({
    spacing: { before: 30, after: 30 },
    numbering: { reference: "numbers", level: 0 },
    children: [
      new TextRun({ text, font: FONT, size: 21, color: "333333" }),
    ],
  });
}

// Helper: info row (for contact, education)
function infoRow(label, value) {
  return new Paragraph({
    spacing: { before: 30, after: 30 },
    children: [
      new TextRun({ text: label + "：", font: FONT, size: 22, bold: true, color: DARK }),
      new TextRun({ text: value, font: FONT, size: 22, color: "333333" }),
    ],
  });
}

// Helper: name + title header
function nameHeader(name, titles) {
  return [
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { after: 20 },
      children: [
        new TextRun({ text: name, font: FONT, size: 44, bold: true, color: DARK }),
      ],
    }),
    new Paragraph({
      alignment: AlignmentType.CENTER,
      spacing: { after: 40 },
      children: [
        new TextRun({ text: titles, font: FONT, size: 22, color: GRAY }),
      ],
    }),
  ];
}

// ============================================================
// CHINESE SECTION
// ============================================================
function chineseSection() {
  return {
    properties: {
      page: {
        size: { width: 11906, height: 16838 },
        margin: { top: 1134, right: 1134, bottom: 1134, left: 1134 },
      },
    },
    headers: {
      default: new Header({
        children: [
          new Paragraph({
            alignment: AlignmentType.RIGHT,
            border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: GOLD, space: 4 } },
            children: [
              new TextRun({ text: "个人简历", font: FONT, size: 18, color: GOLD, italics: true }),
            ],
          }),
        ],
      }),
    },
    footers: {
      default: new Footer({
        children: [
          new Paragraph({
            alignment: AlignmentType.CENTER,
            children: [
              new TextRun({ text: "第 ", font: FONT, size: 18, color: GRAY }),
              new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: GRAY }),
              new TextRun({ text: " 页", font: FONT, size: 18, color: GRAY }),
            ],
          }),
        ],
      }),
    },
    children: [
      // Name & Title
      ...nameHeader("王小华（Lilith Wang）", "供应链项目经理 / ERP 数字化实施顾问 / AI 自动化业务顾问"),

      // Contact info table
      new Table({
        width: { size: 9638, type: WidthType.DXA },
        columnWidths: [3212, 3212, 3214],
        rows: [
          new TableRow({
            children: [
              new TableCell({ borders: thinBorders, width: { size: 3212, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "📞 18923305383", font: FONT, size: 21, color: DARK })] })] }),
              new TableCell({ borders: thinBorders, width: { size: 3212, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "✉ 2492785278@qq.com", font: FONT, size: 21, color: DARK })] })] }),
              new TableCell({ borders: thinBorders, width: { size: 3214, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "📍 中山 · 可远程办公", font: FONT, size: 21, color: DARK })] })] }),
            ],
          }),
        ],
      }),

      // Section 1: Personal Summary
      sectionHeading("一、个人简介"),
      bodyText("拥有 20 余年外资电子制造全链路供应链实战经验，职业覆盖工艺工程、生产管理、采购管控、跨境全球物流全板块，擅长跨部门、跨海外时区团队协同统筹。独立落地多项数字化核心项目：主导领星 ERP 补货模块全流程切换，完成上万条业务数据迁移；搭建 Power Query 自动化数据模型改造 MRP 报表，报表处理效率提升 12 倍；优化跨境物流线路，整体物流成本下降 15%，平台断货率降低 10%；处理供应商倒闭移模应急专项，保障 200 万成品按期交付。"),
      bodyText("精通 SAP、D365、金蝶、领星多套 ERP 全流程实施、数据迁移与上线运维；持有 MOS 微软办公高级证书，擅长数据自动化分析；深耕 AI 数字化工具，熟练运用 Stable Diffusion、ComfyUI 搭建供应链专属 AI 工作流，落地库存、计划场景自动化增效方案。兼具传统供应链业务、ERP 实施、数据自动化、AI 数字化复合能力，可独立统筹数字化转型、流程再造、应急专项全周期项目。"),

      // Section 2: Education
      sectionHeading("二、教育背景"),
      bulletItem("深圳大学 自考本科"),
      bulletItem("湖北大学 大专"),
      bodyText("语言能力：英语可独立完成商务日常沟通"),

      // Section 3: Core Competencies
      sectionHeading("三、核心竞争优势"),
      numberItem("端到端全链路供应链管控：20 年电子制造外资实操经验，精通 MRP 物料计划、PCBA 生产排程、供应商生命周期管理、库存精细化管控、亚马逊/沃尔玛跨境全球物流规划；主导物流线路优化，物流综合成本降低 15%，平台断货率下降 10%；落地供应商移模应急项目，规避 200 万订单交付损失。"),
      numberItem("多品牌 ERP 全流程实施落地：全程负责 SAP、D365、金蝶、领星 ERP 需求调研、流程重构、系统配置、历史数据迁移、员工培训与上线运维；单项目覆盖 100+ 操作人员、十万级业务单据，打通采购-生产-库存-物流数据，消除企业信息孤岛。"),
      numberItem("数据自动化高效降本：基于 Power Query 搭建多源 Excel 自动清洗汇总模型，将 20 份业务报表人工处理时长由 1 天压缩至 2 小时，减少人工计算失误，支撑快速需求预测与物料决策。"),
      numberItem("大中型团队统筹管理：先后管理 300 人生产车间、20 人物料采购团队，搭建标准化供应商考核、生产作业流程体系，统筹人力、产能、物料资源，高效协调跨部门业务冲突。"),
      numberItem("AI 数字化差异化竞争力：熟练掌握 ComfyUI、Stable Diffusion、Trae 平台，自主搭建适配采购、仓储、物料计划场景 AI 自动化工作流，用 AI 工具优化传统供应链重复工作，实现数字化升级。"),
      numberItem("全周期项目与风险管控：独立统筹 ERP 上线、报表数字化改造、物流优化、供应商应急移模等各类专项，覆盖需求、排期、成本、风险、验收全节点，擅长突发供应链风险应急处理。"),

      // Section 4: Skills
      sectionHeading("四、专业技能"),
      subHeading("供应链业务"),
      bodyText("MRP 物料需求计划、PCBA 生产产能排程、亚马逊/沃尔玛跨境全球物流规划、供应商全生命周期管理、采购成本谈判、库存精细化管控、市场需求预测、产线工艺与流程优化、供应链风险应急处理"),
      subHeading("数字化与管理工具"),
      bodyText("项目全生命周期管理、Power Query 数据建模、自动化报表开发、MOS 高级 Office 套件、数据可视化、简易网页制作、跨部门协同、团队管理、ERP 实施运维（SAP/D365/金蝶/领星）"),
      subHeading("AI 自动化技术"),
      bodyText("Stable Diffusion AI 绘图、ComfyUI 可视化工作流搭建、Trae 平台实操、提示词工程、供应链 AI 自动化流程设计、AI 办公智能方案落地"),

      // Section 5: Work Experience
      sectionHeading("五、工作经历"),
      subHeading("全球供应链计划专员｜深圳美宏利通有限公司｜2025.08-2026.06"),
      bulletItem("统筹跨境电商（亚马逊、沃尔玛）全球供应链计划与国际物流调度，平衡备货量，严控库存水平，杜绝大面积断货与呆滞库存"),
      bulletItem("重新规划国际物流渠道与运输路线，优化物流方案，物流综合成本下降 15%，产品平台断货率降低 10%"),
      bulletItem("牵头领星 ERP 补货模块实施与公司整体系统切换，完成 1 万+ 历史物料、订单数据迁移，组织 20 名业务人员培训上线"),
      bulletItem("搭建全球产销需求预测体系，动态调节海内外备货节奏，减少呆滞物料，提升企业资金周转效率"),

      subHeading("物料采购高级主管/经理｜中山欧科电子有限公司｜2006.06-2025.07"),
      bulletItem("制定公司整体采购战略，管理 20 人物料采购团队，搭建标准化供应商分级考核、风险管控体系"),
      bulletItem("持续优化采购单价、物料交付周期，稳定物料供应，大幅降低产线停工待料风险"),
      bulletItem("深度参与 SAP、D365 采购模块配置与业务流程优化，推动采购询价、下单、对账全流程线上标准化"),
      bulletItem("负责年度供应商价格谈判、替代风险物料开发，建立分级供应商资源库与应急备选资源"),

      subHeading("生产管理主管｜中山欧科电子有限公司｜2003.01-2006.05"),
      bulletItem("统筹车间产能规划、PCBA 每日生产排程，管理 300 余人一线生产团队"),
      bulletItem("重构产线工位排布与作业流程，提升车间整体产出与成品良率"),
      bulletItem("协同工程、品质部门完成新品导入、产线工艺改良，统一量产质量管控标准"),

      subHeading("工艺工程师｜中山欧科电子有限公司｜2002.03-2002.12"),
      bulletItem("负责产品工艺设计、产线现场技术支持，快速处理生产工艺异常"),
      bulletItem("跟进新产品导入量产项目，落地工艺优化改善方案"),

      subHeading("工艺工程师｜协昱电子（中山）有限公司｜1999.04-2002.03"),
      bulletItem("跟进新品试产、量产导入，落地工艺改进方案"),
      bulletItem("编制标准化作业指导书、QC 检验图纸，规范车间生产检验标准"),

      // Section 6: Project Highlights
      sectionHeading("六、核心项目成果"),
      subHeading("项目 1：MRP 物料需求报表自动化改造"),
      bodyText("背景：业务需从多系统导出 20 份独立 Excel 报表，人工合并、清洗、计算耗时完整 1 个工作日，数据误差高，物料计划响应滞后。"),
      bodyText("方案：运用 Power Query 搭建自动化数据清洗、汇总、计算模型，统一业务逻辑，实现报表一键自动刷新。"),
      bodyText("成果：报表制作时长压缩至 2 小时内，整体工作效率提升 12 倍，数据准确率大幅提高，支撑快速需求预测与物料采购决策。"),
      bodyText("核心技能：多源异构数据整合、Power Query 建模、需求预测分析、数据可视化报表。"),

      subHeading("项目 2：多套 ERP 系统实施与数字化切换项目"),
      bodyText("适配系统：SAP、D365、金蝶、领星 ERP"),
      bodyText("工作内容：全流程负责业务需求调研、线下流程重构、系统参数配置、历史业务数据迁移、全员操作培训、上线后运维支持。"),
      bodyText("项目规模：单项目覆盖 100+ 内部操作人员，迁移十万级物料、订单、库存业务单据。"),
      bodyText("项目价值：统一企业数字化管理标准，打通采购、生产、库存、跨境物流数据链路，消除内部信息孤岛，实现全业务线上一体化管控。"),

      subHeading("项目 3：供应商倒闭 · 100 套塑胶模具紧急移模应急专项"),
      bodyText("背景：核心供应商突然倒闭，100 余套塑胶模具被扣押，关联成品订单价值 200 万美元面临交付违约风险。"),
      bodyText("方案：结合成品出货计划、MRP 物料需求、现有模具状态，制定完整模具转移、换厂生产落地全方案，同步协调采购、生产、工程三方资源。"),
      bodyText("成果：保障 200 万美元订单成品按期交付，未产生客户索赔；同步优化模具排布与排产节奏，完善供应商风险预案，长期提升供应链供应韧性。"),

      // Section 7: Qualifications
      sectionHeading("七、资质与专项能力"),
      bulletItem("MOS 微软 Office 高级认证：精通 Excel 高级函数、数据透视表、批量自动化办公方案搭建"),
      bulletItem("全周期项目管理：独立统筹数字化、ERP 上线、供应链应急专项，擅长风险预判、跨部门资源协调、进度管控"),
      bulletItem("AI 自动化落地能力：独立搭建完整 ComfyUI 工作流，可针对采购、仓储、物料计划输出 AI 降本增效方案"),
      bulletItem("端到端供应链管理：覆盖研发工艺、生产、采购、跨境物流全链路，擅长搭建企业成本优化、库存管控体系"),
      bulletItem("ERP 实施专项：多套主流制造、跨境电商 ERP 落地实战，熟悉电子制造、跨境电商企业数字化转型痛点"),

      // Section 8: Job Target
      sectionHeading("八、求职意向"),
      bodyText("意向岗位：供应链项目经理、ERP 数字化实施顾问、供应链数字化顾问、AI 自动化业务顾问、全球供应链计划经理"),
      bodyText("期望工作地点：中山市、珠三角城市，可接受远程办公"),
    ],
  };
}

// ============================================================
// ENGLISH SECTION
// ============================================================
function englishSection() {
  return {
    properties: {
      page: {
        size: { width: 11906, height: 16838 },
        margin: { top: 1134, right: 1134, bottom: 1134, left: 1134 },
      },
    },
    headers: {
      default: new Header({
        children: [
          new Paragraph({
            alignment: AlignmentType.RIGHT,
            border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: GOLD, space: 4 } },
            children: [
              new TextRun({ text: "Lilith Wang | Resume", font: FONT, size: 18, color: GOLD, italics: true }),
            ],
          }),
        ],
      }),
    },
    footers: {
      default: new Footer({
        children: [
          new Paragraph({
            alignment: AlignmentType.CENTER,
            children: [
              new TextRun({ text: "Page ", font: FONT, size: 18, color: GRAY }),
              new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 18, color: GRAY }),
            ],
          }),
        ],
      }),
    },
    children: [
      // Name & Title
      ...nameHeader("Lilith Wang (Xiaohua Wang)", "Supply Chain PM / ERP Digital Consultant / AI Automation Advisor"),

      // Contact info table
      new Table({
        width: { size: 9638, type: WidthType.DXA },
        columnWidths: [3212, 3212, 3214],
        rows: [
          new TableRow({
            children: [
              new TableCell({ borders: thinBorders, width: { size: 3212, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "\u260E 18923305383", font: FONT, size: 21, color: DARK })] })] }),
              new TableCell({ borders: thinBorders, width: { size: 3212, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "\u2709 2492785278@qq.com", font: FONT, size: 21, color: DARK })] })] }),
              new TableCell({ borders: thinBorders, width: { size: 3214, type: WidthType.DXA }, margins: cellMargins,
                shading: { fill: LIGHT_GRAY, type: ShadingType.CLEAR },
                children: [new Paragraph({ children: [new TextRun({ text: "\u25C6 Zhongshan · Remote OK", font: FONT, size: 21, color: DARK })] })] }),
            ],
          }),
        ],
      }),

      // Section 1: Professional Summary
      sectionHeading("1. Professional Summary"),
      bodyText("With over 20 years of experience in foreign-invested electronics manufacturing, spanning process engineering, production management, procurement, and global logistics. Proven track record of leading digital transformation initiatives: spearheaded Lingxing ERP replenishment module implementation with 10K+ data migration; built Power Query automated MRP reporting model, improving efficiency by 12x; optimized international logistics routes reducing costs by 15% and stock-out rate by 10%; managed emergency mold transfer project securing $2M order delivery."),
      bodyText("Proficient in SAP, D365, Kingdee, and Lingxing ERP full-cycle implementation, data migration, and operations. MOS Advanced certified with strong data analysis capabilities. Skilled in AI tools including Stable Diffusion and ComfyUI for building supply chain AI workflows. Combines traditional supply chain expertise with ERP implementation, data automation, and AI digital capabilities to drive cost reduction, risk control, and efficiency improvement."),

      // Section 2: Education
      sectionHeading("2. Education"),
      bulletItem("Shenzhen University (Self-study) — Bachelor's Degree"),
      bulletItem("Hubei University — Associate Degree"),
      bodyText("Language: English — Business daily communication proficiency"),

      // Section 3: Core Competencies
      sectionHeading("3. Core Competencies"),
      numberItem("End-to-End Supply Chain Management: 20 years in electronics manufacturing. Expertise in MRP, PCBA production scheduling, supplier lifecycle management, inventory control, Amazon/Walmart cross-border logistics. Reduced logistics costs by 15% and stock-out rate by 10%."),
      numberItem("Multi-ERP Full-Cycle Implementation: Led SAP, D365, Kingdee, Lingxing ERP deployments covering requirements analysis, process redesign, system configuration, data migration, training, and go-live support. Single project scope: 100+ users, 100K+ business records."),
      numberItem("Data Automation & Cost Reduction: Built Power Query automated data cleaning and consolidation model, reducing 20-report manual processing from 1 day to 2 hours, improving efficiency by 12x."),
      numberItem("Large Team Management: Managed 300+ production workforce and 20+ procurement team members. Established standardized supplier evaluation and production SOP systems."),
      numberItem("AI Digital Competency: Proficient in ComfyUI, Stable Diffusion, and Trae platform. Build AI automation workflows for procurement, warehousing, and material planning scenarios."),
      numberItem("Full-Cycle Project & Risk Management: Independently managed ERP rollout, reporting digitalization, logistics optimization, and supplier emergency mold transfer projects covering planning, cost, risk, and acceptance."),

      // Section 4: Skills
      sectionHeading("4. Skills"),
      subHeading("Supply Chain Operations"),
      bodyText("MRP Material Requirements Planning, PCBA Production Scheduling, Amazon/Walmart Cross-border Logistics, Supplier Lifecycle Management, Procurement Cost Negotiation, Inventory Control, Demand Forecasting, Process Optimization, Supply Chain Risk Management"),
      subHeading("Digital & Management Tools"),
      bodyText("Project Lifecycle Management, Power Query Data Modeling, Automated Reporting, MOS Advanced Office Suite, Data Visualization, Cross-functional Collaboration, Team Management, ERP Implementation (SAP/D365/Kingdee/Lingxing)"),
      subHeading("AI & Automation"),
      bodyText("Stable Diffusion AI Drawing, ComfyUI Visual Workflow, Trae Platform, Prompt Engineering, Supply Chain AI Automation, AI Office Solutions"),

      // Section 5: Work Experience
      sectionHeading("5. Work Experience"),
      subHeading("Global Supply Chain Specialist | Shenzhen Meihonglitong Co., Ltd. | Aug 2025 - Jun 2026"),
      bulletItem("Managed cross-border e-commerce (Amazon, Walmart) global supply chain planning and logistics coordination"),
      bulletItem("Redesigned international logistics routes, reducing total logistics costs by 15% and stock-out rate by 10%"),
      bulletItem("Led Lingxing ERP replenishment module implementation, migrating 10K+ historical records and training 20 users"),
      bulletItem("Established global demand forecasting system to optimize inventory turnover and reduce dead stock"),

      subHeading("Senior Procurement Manager | Zhongshan Ouke Electronics Co., Ltd. | Jun 2006 - Jul 2025"),
      bulletItem("Developed corporate procurement strategy, managed 20-person procurement team with standardized supplier evaluation system"),
      bulletItem("Optimized procurement costs and delivery cycles, significantly reducing production line downtime risk"),
      bulletItem("Participated in SAP and D365 procurement module configuration and process optimization"),
      bulletItem("Conducted annual supplier price negotiations and alternative supplier development"),

      subHeading("Production Management Supervisor | Zhongshan Ouke Electronics Co., Ltd. | Jan 2003 - May 2006"),
      bulletItem("Managed 300+ production team, overseeing PCBA daily production scheduling and capacity planning"),
      bulletItem("Reorganized production line layout and workflows, improving output and yield rates"),
      bulletItem("Collaborated with engineering and quality departments on new product introduction and process improvement"),

      subHeading("Process Engineer | Zhongshan Ouke Electronics Co., Ltd. | Mar 2002 - Dec 2002"),
      bulletItem("Provided product process design and on-site technical support for production line"),
      bulletItem("Supported new product pilot runs and mass production process optimization"),

      subHeading("Process Engineer | Xieyu Electronics (Zhongshan) Co., Ltd. | Apr 1999 - Mar 2002"),
      bulletItem("Managed new product trial runs and mass production introduction with process improvements"),
      bulletItem("Created standard operating procedures and QC inspection documentation"),

      // Section 6: Project Highlights
      sectionHeading("6. Project Highlights"),
      subHeading("Project 1: MRP Reporting Automation"),
      bodyText("Challenge: Manual consolidation of 20 Excel reports from multiple systems took 1 full day with high error rates. Solution: Built Power Query automated data cleaning and calculation model. Result: Reduced processing time to 2 hours, 12x efficiency improvement, significantly improved data accuracy."),

      subHeading("Project 2: Multi-ERP System Implementation"),
      bodyText("Systems: SAP, D365, Kingdee, Lingxing ERP. Scope: Full-cycle implementation covering requirements analysis, process redesign, system configuration, data migration, training, and post-launch support. Scale: 100+ users, 100K+ business records. Value: Unified digital management standards, eliminated information silos across procurement, production, inventory, and logistics."),

      subHeading("Project 3: Emergency Mold Transfer — 100+ Sets of Plastic Molds"),
      bodyText("Challenge: Key supplier suddenly went bankrupt, 100+ mold sets held hostage, $2M order at risk. Solution: Developed comprehensive mold transfer plan coordinating procurement, production, and engineering resources. Result: Secured $2M order delivery with zero customer claims; enhanced supplier risk management system."),

      // Section 7: Qualifications
      sectionHeading("7. Qualifications"),
      bulletItem("MOS Microsoft Office Advanced Certification"),
      bulletItem("Full-Cycle Project Management: Independently managed digitalization, ERP, and supply chain emergency projects"),
      bulletItem("AI Automation: Build ComfyUI workflows for procurement, warehousing, and material planning scenarios"),
      bulletItem("End-to-End Supply Chain: Covering R&D process, production, procurement, and cross-border logistics"),
      bulletItem("ERP Implementation: Hands-on experience with SAP, D365, Kingdee, Lingxing for electronics manufacturing and cross-border e-commerce"),

      // Section 8: Job Target
      sectionHeading("8. Job Target"),
      bodyText("Target Roles: Supply Chain Project Manager, ERP Digital Consultant, Supply Chain Digital Advisor, AI Automation Business Consultant, Global Supply Chain Planning Manager"),
      bodyText("Preferred Location: Zhongshan, Pearl River Delta cities, Remote work available"),
    ],
  };
}

// ============================================================
// BUILD DOCUMENT
// ============================================================
const doc = new Document({
  numbering: {
    config: [
      {
        reference: "bullets",
        levels: [{
          level: 0, format: LevelFormat.BULLET, text: "\u2022", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } },
        }],
      },
      {
        reference: "numbers",
        levels: [{
          level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } },
        }],
      },
    ],
  },
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
  },
  sections: [chineseSection(), englishSection()],
});

Packer.toBuffer(doc).then((buffer) => {
  fs.writeFileSync("Lilith_Wang_Resume.docx", buffer);
  console.log("Resume created: Lilith_Wang_Resume.docx (" + (buffer.length / 1024).toFixed(1) + " KB)");
});