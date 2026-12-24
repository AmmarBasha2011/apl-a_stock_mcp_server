"""مولّد تلقائياً — مكتبة a_stock_mcp_server لـ APL.

مكتبة a_stock_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية a_stock_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

A_STOCK_MCP_SERVER_FUNCS = {
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس": "a_stock_mcp_server.base.AStockBase",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_ساف_جلب_بيانات": "a_stock_mcp_server.base.AStockBase.safe_get_data",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_ساف_جلب_فيلد": "a_stock_mcp_server.base.AStockBase.safe_get_field",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_سيتوب_تسجيل": "a_stock_mcp_server.base.AStockBase.setup_logging",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فاليدات_سيمبول": "a_stock_mcp_server.base.AStockBase.validate_symbol",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_بريك": "a_stock_mcp_server.base.AStockBase.format_price",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_بيرسينتاج": "a_stock_mcp_server.base.AStockBase.format_percentage",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_رقم": "a_stock_mcp_server.base.AStockBase.format_number",
    "ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_نتيجة": "a_stock_mcp_server.base.AStockBase.format_result",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك": "a_stock_mcp_server.data_sources.base.BaseDataSource",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_إعداد": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_config",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_بريوريتي": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_priority",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ريلتيم_بريك": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_realtime_price",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ستوك_معلومات": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_stock_info",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ستوك_هيستوري": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_stock_history",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_فينانسيال_بيانات": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_financial_data",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ماركيت_سوماري": "a_stock_mcp_server.data_sources.base.BaseDataSource.get_market_summary",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_هل_ينابليد": "a_stock_mcp_server.data_sources.base.BaseDataSource.is_enabled",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_هيلث_تشيك": "a_stock_mcp_server.data_sources.base.BaseDataSource.health_check",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_بيانات_ساورك_إعداد": "a_stock_mcp_server.data_sources.base.DataSourceConfig",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ريلتيم_بريك": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_realtime_price",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ستوك_معلومات": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_stock_info",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ستوك_هيستوري": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_stock_history",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_فينانسيال_بيانات": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_financial_data",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ماركيت_سوماري": "a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_market_summary",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_امسح_ذاكرة_مؤقتة": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.clear_cache",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_بيانات": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_data",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_ساورك_معلومات": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_source_info",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_ينابليد_ساورسيس": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_enabled_sources",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_ريجيستير_ساورك": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.register_source",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_هيلث_تشيك_كل": "a_stock_mcp_server.data_sources.source_manager.DataSourceManager.health_check_all",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير": "a_stock_mcp_server.data_sources.source_manager.CacheManager",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_امسح": "a_stock_mcp_server.data_sources.source_manager.CacheManager.clear",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_جلب": "a_stock_mcp_server.data_sources.source_manager.CacheManager.get",
    "ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_ضبط": "a_stock_mcp_server.data_sources.source_manager.CacheManager.set",
    "ا_ستوك_مكب_سيرفير_تولس_أساس_أساس_تول": "a_stock_mcp_server.tools.base.BaseTool",
    "ا_ستوك_مكب_سيرفير_تولس_أساس_أساس_تول_يكسيكوت": "a_stock_mcp_server.tools.base.BaseTool.execute",
    "ا_ستوك_مكب_سيرفير_تولس_ريلتيم_بريك_ريلتيم_بريك_تول": "a_stock_mcp_server.tools.realtime_price.RealtimePriceTool",
    "ا_ستوك_مكب_سيرفير_تولس_ستوك_معلومات_ستوك_معلومات_تول": "a_stock_mcp_server.tools.stock_info.StockInfoTool",
    "ا_ستوك_مكب_سيرفير_تولس_ستوك_هيستوري_ستوك_هيستوري_تول": "a_stock_mcp_server.tools.stock_history.StockHistoryTool",
    "ا_ستوك_مكب_سيرفير_تولس_فينانسيال_بيانات_فينانسيال_بيانات_تول": "a_stock_mcp_server.tools.financial_data.FinancialDataTool",
    "ا_ستوك_مكب_سيرفير_تولس_ماركيت_سوماري_ماركيت_سوماري_تول": "a_stock_mcp_server.tools.market_summary.MarketSummaryTool",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت": "a_stock_mcp_server.test_client.AStockTestClient",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_استدعاء_تول": "a_stock_mcp_server.test_client.AStockTestClient.call_tool",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_جلب_ساورك_معلومات": "a_stock_mcp_server.test_client.AStockTestClient.get_source_info",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_قائمة_تولس": "a_stock_mcp_server.test_client.AStockTestClient.list_tools",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_هيلث_تشيك": "a_stock_mcp_server.test_client.AStockTestClient.health_check",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_ديمو_وساج": "a_stock_mcp_server.test_client.demo_usage",
    "ا_ستوك_مكب_سيرفير_تيست_كلينت_كويك_تيست": "a_stock_mcp_server.test_client.quick_test",
    "ا_ستوك_مكب_سيرفير_سيرفير_A_ستوك_MCP_سيرفير": "a_stock_mcp_server.server.AStockMCPServer",
    "ا_ستوك_مكب_سيرفير_سيرفير_A_ستوك_MCP_سيرفير_شغّل": "a_stock_mcp_server.server.AStockMCPServer.run",
    "ا_ستوك_مكب_سيرفير_سيرفير_مين": "a_stock_mcp_server.server.main",
    "ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ستوك_بريك": "a_stock_mcp_server.cli_tool.query_stock_price",
    "ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ستوك_معلومات": "a_stock_mcp_server.cli_tool.query_stock_info",
    "ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ماركيت_سوماري": "a_stock_mcp_server.cli_tool.query_market_summary",
    "ا_ستوك_مكب_سيرفير_كلي_تول_مين": "a_stock_mcp_server.cli_tool.main",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست": "a_stock_mcp_server.local_test.AStockLocalTest",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_استدعاء_تول": "a_stock_mcp_server.local_test.AStockLocalTest.call_tool",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ريلتيم_بريك": "a_stock_mcp_server.local_test.AStockLocalTest.get_realtime_price",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ستوك_معلومات": "a_stock_mcp_server.local_test.AStockLocalTest.get_stock_info",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ماركيت_سوماري": "a_stock_mcp_server.local_test.AStockLocalTest.get_market_summary",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_سيتوب_هاندليرس": "a_stock_mcp_server.local_test.AStockLocalTest.setup_handlers",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_فورمات_نتيجة": "a_stock_mcp_server.local_test.AStockLocalTest.format_result",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_قائمة_تولس": "a_stock_mcp_server.local_test.AStockLocalTest.list_tools",
    "ا_ستوك_مكب_سيرفير_لوكال_تيست_ديمو_وساج": "a_stock_mcp_server.local_test.demo_usage",
}

A_STOCK_MCP_SERVER_CONSTS = {
}

IMPORT_MODULES = ['a_stock_mcp_server', 'a_stock_mcp_server.base', 'a_stock_mcp_server.cli_tool', 'a_stock_mcp_server.data_sources.akshare_source', 'a_stock_mcp_server.data_sources.base', 'a_stock_mcp_server.data_sources.source_manager', 'a_stock_mcp_server.local_test', 'a_stock_mcp_server.server', 'a_stock_mcp_server.test_client', 'a_stock_mcp_server.tools.base', 'a_stock_mcp_server.tools.financial_data', 'a_stock_mcp_server.tools.market_summary', 'a_stock_mcp_server.tools.realtime_price', 'a_stock_mcp_server.tools.stock_history', 'a_stock_mcp_server.tools.stock_info']
IMPORT_CHECK = r"(?<![\w.])(?:a_stock_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

A_STOCK_MCP_SERVER_HELP = [
    "# a_stock_mcp_server - مكتبة a_stock_mcp_server للغة APL",
]

_A_STOCK_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _a_stock_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in A_STOCK_MCP_SERVER_CONSTS:
        return A_STOCK_MCP_SERVER_CONSTS[word]
    if word in A_STOCK_MCP_SERVER_FUNCS:
        return A_STOCK_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def A_STOCK_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _A_STOCK_MCP_SERVER_TOKEN.sub(_a_stock_mcp_server_replace, text)
