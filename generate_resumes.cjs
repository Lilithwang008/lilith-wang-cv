const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
        AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
        LevelFormat, PageBreak } = require('docx');

// ====== Helper Functions ======
const border = { style: BorderStyle.SINGLE, size: 1, color: "999999" };
const borders = { top: border, bottom: border, left: border, right: border };
const cellMargins = { top: 60, bottom: 60, left: 100, right: 100 };

function heading1(text) {
    return new Paragraph({
        spacing: { before: 300, after: 200 },
        children: [new TextRun({ text, bold: true, size: 28, font: "Microsoft YaHei", color: "1F3864" })]
    });
}

function heading2(text) {
    return new Paragraph({
        spacing: { before: 200, after: 120 },
        children: [new TextRun({ text, bold: true, size: 24, font: "Microsoft YaHei", color: "2E5090" })]
    });
}

function normalPara(text, opts = {}) {
    return new Paragraph({
        spacing: { after: 100, line: 360 },
        children: [new TextRun({ text, size: 21, font: "Microsoft YaHei", ...opts })]
    });
}

function bulletPara(text, boldPrefix = "") {
    const children = [];
    if (boldPrefix) {
        children.push(new TextRun({ text: boldPrefix, bold: true, size: 21, font: "Microsoft YaHei" }));
    }
    children.push(new TextRun({ text, size: 21, font: "Microsoft YaHei" }));
    return new Paragraph({
        spacing: { after: 60, line: 340 },
        indent: { left: 400, hanging: 200 },
        children: [new TextRun({ text: "• ", size: 21, font: "Microsoft YaHei" }), ...children]
    });
}

function infoRow(label, value) {
    return new Paragraph({
        spacing: { after: 60 },
        children: [
            new TextRun({ text: label, bold: true, size: 21, font: "Microsoft YaHei", color: "333333" }),
            new TextRun({ text: value, size: 21, font: "Microsoft YaHei" })
        ]
    });
}

// ====== CHINESE VERSION ======
function createChineseDoc() {
    const children = [];

    // Title
    children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 200 },
        children: [new TextRun({ text: "个人简历", bold: true, size: 36, font: "Microsoft YaHei", color: "1F3864" })]
    }));

    // 基本信息
    children.push(heading1("基本信息"));
    children.push(infoRow("姓名：", "王小华（Lilith Wang）"));
    children.push(infoRow("现居地：", "中山，可接受珠三角通勤、远程办公"));
    children.push(infoRow("联系电话：", "18923305383"));
    children.push(infoRow("电子邮箱：", "2492785278@qq.com"));
    children.push(infoRow("求职意向：", "供应链项目经理 / ERP 数字化实施顾问 / 供应链数字化顾问 / AI 自动化业务顾问"));

    // 一、个人简介
    children.push(heading1("一、个人简介"));
    children.push(normalPara("拥有 20 余年外资电子制造全链路供应链实战经验，职业覆盖工艺工程、生产管理、采购管控、跨境全球物流全板块，擅长跨部门、跨海外时区团队协同统筹。独立落地多项数字化核心项目：主导领星 ERP 补货模块全流程切换，完成上万条业务数据迁移；搭建 Power Query 自动化数据模型改造 MRP 报表，报表处理效率提升 12 倍；优化跨境物流线路，整体物流成本下降 15%，平台断货率降低 10%；处理供应商倒闭移模应急专项，保障 200 万成品按期交付。精通 SAP、D365、金蝶、领星多套 ERP 全流程实施、数据迁移与上线运维；持有 MOS 微软办公高级证书，擅长数据自动化分析；深耕 AI 数字化工具，熟练运用 Stable Diffusion、ComfyUI 搭建供应链专属 AI 工作流，落地库存、计划场景自动化增效方案。兼具传统供应链业务、ERP 实施、数据自动化、AI 数字化复合能力，可独立统筹数字化转型、流程再造、应急专项全周期项目，以数据与技术双手段实现企业降本、控风险、提周转。"));

    // 二、教育背景
    children.push(heading1("二、教育背景"));
    children.push(bulletPara("深圳大学 自考本科"));
    children.push(bulletPara("湖北大学 大专"));
    children.push(bulletPara("语言能力：英语可独立完成商务日常沟通"));

    // 三、核心竞争优势
    children.push(heading1("三、核心竞争优势"));

    children.push(heading2("端到端全链路供应链管控"));
    children.push(normalPara("20 年电子制造行业外资实操经验，精通 MRP 物料计划、PCBA 生产排程、供应商生命周期管理、库存精细化管控、亚马逊/沃尔玛跨境全球物流规划；主导物流线路优化，物流综合成本降低 15%，平台断货率下降 10%；落地供应商移模应急项目，规避 200 万订单交付损失。"));

    children.push(heading2("多品牌 ERP 全流程实施落地"));
    children.push(normalPara("全程负责 SAP、D365、金蝶、领星 ERP 需求调研、流程重构、系统配置、历史数据迁移、员工培训与上线运维；单项目覆盖 100+ 操作人员、十万级业务单据，打通采购-生产-库存-物流数据，消除企业信息孤岛。"));

    children.push(heading2("数据自动化高效降本"));
    children.push(normalPara("基于 Power Query 搭建多源 Excel 自动清洗汇总模型，将 20 份业务报表人工处理时长由 1 天压缩至 2 小时，减少人工计算失误，支撑快速需求预测与物料决策。"));

    children.push(heading2("大中型团队统筹管理"));
    children.push(normalPara("先后管理 300 人生产车间、20 人物料采购团队，搭建标准化供应商考核、生产作业流程体系，统筹人力、产能、物料资源，高效协调跨部门业务冲突。"));

    children.push(heading2("AI 数字化差异化竞争力"));
    children.push(normalPara("熟练掌握 ComfyUI、Stable Diffusion、Trae 平台，自主搭建适配采购、仓储、物料计划场景 AI 自动化工作流，用 AI 工具优化传统供应链重复工作，实现数字化升级。"));

    children.push(heading2("全周期项目与风险管控"));
    children.push(normalPara("独立统筹 ERP 上线、报表数字化改造、物流优化、供应商应急移模等各类专项，覆盖需求、排期、成本、风险、验收全节点，擅长突发供应链风险应急处理。"));

    // 四、专业技能
    children.push(heading1("四、专业技能"));

    children.push(heading2("供应链业务"));
    children.push(normalPara("MRP 物料需求计划、PCBA 生产产能排程、亚马逊/沃尔玛跨境全球物流规划、供应商全生命周期管理、采购成本谈判、库存精细化管控、市场需求预测、产线工艺与流程优化、供应链风险应急处理"));

    children.push(heading2("数字化与管理工具"));
    children.push(normalPara("项目全生命周期管理、Power Query 数据建模、自动化报表开发、MOS 高级 Office 套件、数据可视化、简易网页制作、跨部门协同、团队管理、ERP 实施运维（SAP/D365/金蝶/领星）"));

    children.push(heading2("AI 自动化技术"));
    children.push(normalPara("Stable Diffusion AI 绘图、ComfyUI 可视化工作流搭建、Trae 平台实操、提示词工程、供应链 AI 自动化流程设计、AI 办公智能方案落地"));

    // 五、工作经历
    children.push(heading1("五、工作经历"));

    children.push(heading2("全球供应链计划专员｜深圳美宏利通有限公司｜2025.08-2026.06"));
    children.push(bulletPara("统筹跨境电商（亚马逊、沃尔玛）全球供应链计划与国际物流调度，平衡备货量，严控库存水平，杜绝大面积断货与呆滞库存"));
    children.push(bulletPara("重新规划国际物流渠道与运输路线，优化物流方案，物流综合成本下降 15%，产品平台断货率降低 10%"));
    children.push(bulletPara("牵头领星 ERP 补货模块实施与公司整体系统切换，完成 1 万+ 历史物料、订单数据迁移，组织 20 名业务人员培训上线"));
    children.push(bulletPara("搭建全球产销需求预测体系，动态调节海内外备货节奏，减少呆滞物料，提升企业资金周转效率"));

    children.push(heading2("物料采购高级主管/经理｜中山欧科电子有限公司｜2006.06-2025.07"));
    children.push(bulletPara("制定公司整体采购战略，管理 20 人物料采购团队，搭建标准化供应商分级考核、风险管控体系"));
    children.push(bulletPara("持续优化采购单价、物料交付周期，稳定物料供应，大幅降低产线停工待料风险"));
    children.push(bulletPara("深度参与 SAP、D365 采购模块配置与业务流程优化，推动采购询价、下单、对账全流程线上标准化"));
    children.push(bulletPara("负责年度供应商价格谈判、替代风险物料开发，建立分级供应商资源库与应急备选资源"));

    children.push(heading2("生产管理主管｜中山欧科电子有限公司｜2003.01-2006.05"));
    children.push(bulletPara("统筹车间产能规划、PCBA 每日生产排程，管理 300 余人一线生产团队"));
    children.push(bulletPara("重构产线工位排布与作业流程，提升车间整体产出与成品良率"));
    children.push(bulletPara("协同工程、品质部门完成新品导入、产线工艺改良，统一量产质量管控标准"));

    children.push(heading2("工艺工程师｜中山欧科电子有限公司｜2002.03-2002.12"));
    children.push(bulletPara("负责产品工艺设计、产线现场技术支持，快速处理生产工艺异常"));
    children.push(bulletPara("跟进新产品导入量产项目，落地工艺优化改善方案"));
    children.push(bulletPara("沉淀制造业产品、工艺底层业务逻辑，搭建完整行业业务认知"));

    children.push(heading2("工艺工程师｜协昱电子（中山）有限公司｜1999.04-2002.03"));
    children.push(bulletPara("跟进新品试产、量产导入，落地工艺改进方案"));
    children.push(bulletPara("编制标准化作业指导书、QC 检验图纸，规范车间生产检验标准"));

    // 六、核心项目成果
    children.push(heading1("六、核心项目成果"));

    children.push(heading2("项目 1：MRP 物料需求报表自动化改造"));
    children.push(normalPara("项目背景：业务需从多系统导出 20 份独立 Excel 报表，人工合并、清洗、计算耗时完整 1 个工作日，数据误差高，物料计划响应滞后。"));
    children.push(normalPara("实施方案：运用 Power Query 搭建自动化数据清洗、汇总、计算模型，统一业务逻辑，实现报表一键自动刷新。"));
    children.push(normalPara("落地成果：报表制作时长压缩至 2 小时内，整体工作效率提升 12 倍，数据准确率大幅提高，支撑快速需求预测与物料采购决策。"));
    children.push(normalPara("核心技能：多源异构数据整合、Power Query 建模、需求预测分析、数据可视化报表。"));

    children.push(heading2("项目 2：多套 ERP 系统实施与数字化切换项目"));
    children.push(normalPara("适配系统：SAP、D365、金蝶、领星 ERP"));
    children.push(normalPara("工作内容：全流程负责业务需求调研、线下流程重构、系统参数配置、历史业务数据迁移、全员操作培训、上线后运维支持。"));
    children.push(normalPara("项目规模：单项目覆盖 100+ 内部操作人员，迁移十万级物料、订单、库存业务单据。"));
    children.push(normalPara("项目价值：统一企业数字化管理标准，打通采购、生产、库存、跨境物流数据链路，消除内部信息孤岛，实现全业务线上一体化管控。"));

    children.push(heading2("项目 3：供应商倒闭·100 套塑胶模具紧急移模应急专项"));
    children.push(normalPara("适配系统：SAP"));
    children.push(normalPara("工作内容：结合成品出货计划、MRP 物料需求、现有模具状态，制定完整 100 余套塑胶模具转移、换厂生产落地全方案，同步协调采购、生产、工程三方资源。"));
    children.push(normalPara("项目规模：涉及塑胶模具 100 余套，关联成品订单价值 200 万美元。"));
    children.push(normalPara("项目价值：保障 200 万美元订单成品按期交付，未产生客户索赔；同步优化模具排布与排产节奏，完善供应商风险预案，长期提升供应链供应韧性。"));

    // 七、资质与专项能力
    children.push(heading1("七、资质与专项能力"));
    children.push(bulletPara("MOS 微软 Office 高级认证：精通 Excel 高级函数、数据透视表、批量自动化办公方案搭建"));
    children.push(bulletPara("全周期项目管理：独立统筹数字化、ERP 上线、供应链应急专项，擅长风险预判、跨部门资源协调、进度管控"));
    children.push(bulletPara("AI 自动化落地能力：独立搭建完整 ComfyUI 工作流，可针对采购、仓储、物料计划输出 AI 降本增效方案"));
    children.push(bulletPara("端到端供应链管理：覆盖研发工艺、生产、采购、跨境物流全链路，擅长搭建企业成本优化、库存管控体系"));
    children.push(bulletPara("ERP 实施专项：多套主流制造、跨境电商 ERP 落地实战，熟悉电子制造、跨境电商企业数字化转型痛点"));

    // 八、求职意向
    children.push(heading1("八、求职意向"));
    children.push(normalPara("意向岗位：供应链项目经理、ERP 数字化实施顾问、供应链数字化顾问、AI 自动化业务顾问、全球供应链计划经理"));
    children.push(normalPara("期望工作地点：中山市、珠三角城市，可接受远程办公"));

    return new Document({
        styles: {
            default: { document: { run: { font: "Microsoft YaHei", size: 21 } } }
        },
        sections: [{ children }]
    });
}

// ====== BILINGUAL VERSION ======
function createBilingualDoc() {
    const children = [];

    // Title
    children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 100 },
        children: [new TextRun({ text: "个人简历", bold: true, size: 36, font: "Microsoft YaHei", color: "1F3864" })]
    }));
    children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 200 },
        children: [new TextRun({ text: "RÉSUMÉ", bold: true, size: 28, font: "Arial", color: "666666", italics: true })]
    }));

    // 基本信息 / Basic Info
    children.push(heading1("基本信息 / Basic Information"));
    children.push(infoRow("姓名 / Name：", "王小华（Lilith Wang）"));
    children.push(infoRow("现居地 / Location：", "中山 Zhongshan, Guangdong — 可接受珠三角通勤、远程办公 / Commuting within PRD, remote work available"));
    children.push(infoRow("电话 / Phone：", "18923305383"));
    children.push(infoRow("邮箱 / Email：", "2492785278@qq.com"));
    children.push(infoRow("求职意向 / Target：", "供应链项目经理 / ERP 数字化实施顾问 / AI 自动化业务顾问 / Supply Chain PM, ERP Consultant, AI Automation Advisor"));

    // 一、个人简介 / Professional Summary
    children.push(heading1("一、个人简介 / Professional Summary"));
    children.push(new Paragraph({
        spacing: { after: 100, line: 360 },
        children: [new TextRun({ text: "拥有 20 余年外资电子制造全链路供应链实战经验，覆盖工艺工程、生产管理、采购管控、跨境物流。精通 SAP、D365、金蝶、领星 ERP 实施，持有 MOS 高级证书，深耕 AI 自动化领域。", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 100, line: 360 },
        children: [new TextRun({ text: "20+ years of end-to-end supply chain experience in foreign-invested electronics manufacturing, spanning process engineering, production management, procurement, and global logistics. Proficient in SAP, D365, Kingdee, Lingxing ERP implementation. MOS Advanced certified, specializing in AI automation.", size: 21, font: "Arial", italics: true, color: "444444" })]
    }));

    // 二、教育背景 / Education
    children.push(heading1("二、教育背景 / Education"));
    children.push(bulletPara("深圳大学 自考本科 / Self-study Bachelor's — Shenzhen University"));
    children.push(bulletPara("湖北大学 大专 / Associate Degree — Hubei University"));
    children.push(bulletPara("语言能力 / Language：英语可独立完成商务日常沟通 / English: Daily business communication"));

    // 三、核心竞争优势 / Core Strengths
    children.push(heading1("三、核心竞争优势 / Core Strengths"));

    children.push(heading2("端到端全链路供应链管控 / End-to-End Supply Chain Management"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "20 年电子制造行业外资实操经验，物流成本降低 15%，断货率下降 10%", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 120, line: 340 },
        children: [new TextRun({ text: "20 years in electronics manufacturing, 15% logistics cost reduction, 10% stock-out rate decrease.", size: 21, font: "Arial", italics: true, color: "444444" })]
    }));

    children.push(heading2("多品牌 ERP 全流程实施 / Multi-ERP Full-Cycle Implementation"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "SAP、D365、金蝶、领星 ERP 实施，覆盖 100+ 用户、十万级数据", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 120, line: 340 },
        children: [new TextRun({ text: "SAP, D365, Kingdee, Lingxing ERP implementation covering 100+ users, 100K+ data records.", size: 21, font: "Arial", italics: true, color: "444444" })]
    }));

    children.push(heading2("数据自动化高效降本 / Data Automation for Cost Efficiency"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "Power Query 将 20 份报表处理时间从 1 天压缩至 2 小时，效率提升 12 倍", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 120, line: 340 },
        children: [new TextRun({ text: "Power Query automation reduced 20-report processing from 1 day to 2 hours — 12x efficiency gain.", size: 21, font: "Arial", italics: true, color: "444444" })]
    }));

    children.push(heading2("AI 数字化差异化竞争力 / AI Digital Competitiveness"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "ComfyUI、Stable Diffusion、Trae 平台搭建 AI 自动化工作流", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 120, line: 340 },
        children: [new TextRun({ text: "Build AI automation workflows with ComfyUI, Stable Diffusion, and Trae platform.", size: 21, font: "Arial", italics: true, color: "444444" })]
    }));

    // 四、专业技能 / Skills
    children.push(heading1("四、专业技能 / Skills"));

    children.push(heading2("供应链业务 / Supply Chain"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "MRP 物料需求计划、PCBA 生产排程、跨境物流规划、供应商管理、采购谈判、库存管控、需求预测 / MRP, PCBA scheduling, global logistics, supplier management, procurement, inventory control, demand forecasting", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("数字化与管理工具 / Digital & Management Tools"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "Power Query 数据建模、MOS 高级 Office、项目管理、ERP 实施（SAP/D365/金蝶/领星）/ Power Query, MOS Advanced Office, Project Management, ERP (SAP/D365/Kingdee/Lingxing)", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("AI 自动化技术 / AI Automation"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "Stable Diffusion、ComfyUI、Trae、提示词工程、AI 自动化流程设计 / SD, ComfyUI, Trae, Prompt Engineering, AI Workflow Design", size: 21, font: "Microsoft YaHei" })]
    }));

    // 五、工作经历 / Work Experience
    children.push(heading1("五、工作经历 / Work Experience"));

    children.push(heading2("全球供应链计划专员 / Global Supply Chain Planner ｜ Shenzhen Meihong Litong Co., Ltd. ｜ 2025.08-2026.06"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "统筹跨境电商（亚马逊、沃尔玛）全球供应链计划与国际物流调度；物流成本下降 15%，断货率降低 10%；牵头领星 ERP 补货模块实施 / Managed global supply chain planning for Amazon & Walmart; 15% logistics cost reduction, 10% stock-out decrease; led Lingxing ERP replenishment module implementation.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("物料采购高级主管/经理 / Senior Procurement Manager ｜ Zhongshan Ouke Electronics ｜ 2006.06-2025.07"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "管理 20 人物料采购团队，制定采购战略；参与 SAP、D365 采购模块配置与优化 / Managed 20-person procurement team; participated in SAP & D365 procurement module configuration and optimization.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("生产管理主管 / Production Supervisor ｜ Zhongshan Ouke Electronics ｜ 2003.01-2006.05"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "统筹车间产能规划，管理 300+ 人生产团队；重构产线工位排布与作业流程 / Managed production capacity planning and 300+ production staff; restructured workstation layout and workflows.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("工艺工程师 / Process Engineer ｜ Zhongshan Ouke Electronics ｜ 2002.03-2002.12"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "负责产品工艺设计、产线技术支持；跟进新产品导入量产项目 / Product process design, production line technical support, NPI mass production follow-up.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("工艺工程师 / Process Engineer ｜ Xieyu Electronics (Zhongshan) ｜ 1999.04-2002.03"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "跟进新品试产、量产导入，落地工艺改进方案；编制标准化作业指导书 / NPI trial run, mass production introduction, process improvement, standardized work instructions.", size: 21, font: "Microsoft YaHei" })]
    }));

    // 六、核心项目成果 / Key Projects
    children.push(heading1("六、核心项目成果 / Key Projects"));

    children.push(heading2("项目 1 / Project 1: MRP 物料需求报表自动化改造 / MRP Report Automation"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "Power Query 自动化数据清洗模型，将 20 份报表处理时间从 1 天压缩至 2 小时，效率提升 12 倍 / Built Power Query automated data cleaning model, reducing 20-report processing from 1 day to 2 hours, achieving 12x efficiency gain.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("项目 2 / Project 2: 多套 ERP 系统实施与数字化切换 / Multi-ERP Implementation"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "SAP、D365、金蝶、领星 ERP 全流程实施，覆盖 100+ 用户，迁移十万级业务单据 / Full-cycle ERP implementation for SAP, D365, Kingdee, Lingxing, covering 100+ users and 100K+ business documents.", size: 21, font: "Microsoft YaHei" })]
    }));

    children.push(heading2("项目 3 / Project 3: 供应商倒闭·100 套塑胶模具紧急移模 / Emergency Mold Transfer"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 340 },
        children: [new TextRun({ text: "100+ 套塑胶模具转移方案，保障 200 万美元订单按期交付 / Coordinated transfer of 100+ plastic molds, ensuring on-time delivery of $2M worth of orders.", size: 21, font: "Microsoft YaHei" })]
    }));

    // 七、资质与专项能力 / Certifications
    children.push(heading1("七、资质与专项能力 / Certifications & Expertise"));
    children.push(bulletPara("MOS 微软 Office 高级认证 / MOS Advanced Certification"));
    children.push(bulletPara("全周期项目管理 / Full-cycle Project Management"));
    children.push(bulletPara("AI 自动化落地能力 / AI Automation Implementation"));
    children.push(bulletPara("端到端供应链管理 / End-to-End Supply Chain Management"));
    children.push(bulletPara("ERP 实施专项 / ERP Implementation Specialist"));

    // 八、求职意向 / Job Intention
    children.push(heading1("八、求职意向 / Job Intention"));
    children.push(new Paragraph({
        spacing: { after: 60, line: 360 },
        children: [new TextRun({ text: "意向岗位：供应链项目经理、ERP 数字化实施顾问、AI 自动化业务顾问、全球供应链计划经理 / Target: Supply Chain PM, ERP Consultant, AI Automation Advisor, Global Supply Chain Planner", size: 21, font: "Microsoft YaHei" })]
    }));
    children.push(new Paragraph({
        spacing: { after: 60, line: 360 },
        children: [new TextRun({ text: "期望工作地点：中山市、珠三角城市，可接受远程办公 / Location: Zhongshan, PRD cities, remote work available", size: 21, font: "Microsoft YaHei" })]
    }));

    return new Document({
        styles: {
            default: { document: { run: { font: "Microsoft YaHei", size: 21 } } }
        },
        sections: [{ children }]
    });
}

// ====== GENERATE BOTH ======
async function main() {
    // Chinese version
    const chineseDoc = createChineseDoc();
    const chineseBuffer = await Packer.toBuffer(chineseDoc);
    fs.writeFileSync("Lilith_Wang_Resume_CN.docx", chineseBuffer);
    console.log("✅ Chinese resume created: Lilith_Wang_Resume_CN.docx");

    // Bilingual version
    const bilingualDoc = createBilingualDoc();
    const bilingualBuffer = await Packer.toBuffer(bilingualDoc);
    fs.writeFileSync("Lilith_Wang_Resume_Bilingual.docx", bilingualBuffer);
    console.log("✅ Bilingual resume created: Lilith_Wang_Resume_Bilingual.docx");
}

main().catch(console.error);