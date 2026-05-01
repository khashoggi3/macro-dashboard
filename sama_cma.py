"""
روابط ومرجعيات تقارير SAMA و CMA
ملاحظة: هذه التقارير تُنشر كـ PDF، لذا نوفر روابط مباشرة لأحدث التقارير
"""
from datetime import datetime


SAMA_REPORTS = {
    "monthly_statistical_bulletin": {
        "name": "النشرة الإحصائية الشهرية",
        "url": "https://www.sama.gov.sa/ar-sa/EconomicReports/Pages/MonthlyStatistics.aspx",
        "frequency": "monthly",
        "description": "بيانات شاملة: عرض النقد، الاحتياطيات، القروض، الودائع"
    },
    "annual_report": {
        "name": "التقرير السنوي",
        "url": "https://www.sama.gov.sa/ar-sa/EconomicReports/Pages/AnnualReport.aspx",
        "frequency": "annual",
        "description": "أهم تقرير عن الاقتصاد السعودي"
    },
    "financial_stability": {
        "name": "تقرير الاستقرار المالي",
        "url": "https://www.sama.gov.sa/ar-sa/EconomicReports/Pages/FinancialStability.aspx",
        "frequency": "annual",
        "description": "تقييم مخاطر النظام المالي السعودي"
    },
    "quarterly_economic": {
        "name": "النشرة الاقتصادية الفصلية",
        "url": "https://www.sama.gov.sa/ar-sa/EconomicReports/Pages/QuarterlyEconomic.aspx",
        "frequency": "quarterly",
        "description": "تحليل ربعي للاقتصاد"
    },
}

CMA_REPORTS = {
    "annual_report": {
        "name": "التقرير السنوي لهيئة السوق المالية",
        "url": "https://cma.org.sa/Market/Reports/Pages/default.aspx",
        "frequency": "annual",
        "description": "تقرير شامل عن السوق المالية"
    },
    "market_statistics": {
        "name": "إحصائيات السوق",
        "url": "https://cma.org.sa/Market/Reports/Pages/default.aspx",
        "frequency": "monthly",
        "description": "بيانات التداول والقيمة السوقية"
    },
    "investor_classification": {
        "name": "تصنيف المستثمرين",
        "url": "https://cma.org.sa/Market/Reports/Pages/default.aspx",
        "frequency": "weekly",
        "description": "نسب التداول حسب نوع المستثمر"
    },
}

TADAWUL_RESOURCES = {
    "live_market": {
        "name": "السوق المباشر",
        "url": "https://www.saudiexchange.sa/wps/portal/saudiexchange/home"
    },
    "indices": {
        "name": "المؤشرات",
        "url": "https://www.saudiexchange.sa/wps/portal/saudiexchange/markets/indices"
    },
    "market_summary": {
        "name": "ملخص السوق اليومي",
        "url": "https://www.saudiexchange.sa/wps/portal/saudiexchange/markets/reports-and-publications"
    },
}

KEY_INDICATORS_LINKS = {
    "saudi_inflation": {
        "name": "التضخم في السعودية (GASTAT)",
        "url": "https://www.stats.gov.sa/ar/14",
    },
    "saudi_gdp": {
        "name": "الناتج المحلي السعودي",
        "url": "https://www.stats.gov.sa/ar/823",
    },
    "saudi_budget": {
        "name": "الميزانية العامة",
        "url": "https://www.mof.gov.sa/financialreport/Pages/default.aspx",
    },
    "us_fed": {
        "name": "الفيدرالي الأمريكي - قرارات",
        "url": "https://www.federalreserve.gov/monetarypolicy.htm",
    },
    "us_cpi": {
        "name": "التضخم الأمريكي CPI",
        "url": "https://www.bls.gov/cpi/",
    },
}
