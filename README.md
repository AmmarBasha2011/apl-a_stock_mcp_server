# مكتبة a_stock_mcp_server للغة APL

مكتبة a_stock_mcp_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `a_stock_mcp_server`.

## التثبيت

```
عمار مكتبة تحميل a_stock_mcp_server
```

أو من داخل مشروعك:

```apl
استورد a_stock_mcp_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `a_stock_mcp_server`، فلازم تكون متسطبة:

```
pip install a-stock-mcp-server
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس` | `a_stock_mcp_server.base.AStockBase` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_ساف_جلب_بيانات` | `a_stock_mcp_server.base.AStockBase.safe_get_data` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_ساف_جلب_فيلد` | `a_stock_mcp_server.base.AStockBase.safe_get_field` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_سيتوب_تسجيل` | `a_stock_mcp_server.base.AStockBase.setup_logging` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فاليدات_سيمبول` | `a_stock_mcp_server.base.AStockBase.validate_symbol` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_بريك` | `a_stock_mcp_server.base.AStockBase.format_price` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_بيرسينتاج` | `a_stock_mcp_server.base.AStockBase.format_percentage` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_رقم` | `a_stock_mcp_server.base.AStockBase.format_number` | دالة |
| `ا_ستوك_مكب_سيرفير_أساس_A_ستوك_أساس_فورمات_نتيجة` | `a_stock_mcp_server.base.AStockBase.format_result` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك` | `a_stock_mcp_server.data_sources.base.BaseDataSource` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_إعداد` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_config` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_بريوريتي` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_priority` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ريلتيم_بريك` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_realtime_price` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ستوك_معلومات` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_stock_info` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ستوك_هيستوري` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_stock_history` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_فينانسيال_بيانات` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_financial_data` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_جلب_ماركيت_سوماري` | `a_stock_mcp_server.data_sources.base.BaseDataSource.get_market_summary` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_هل_ينابليد` | `a_stock_mcp_server.data_sources.base.BaseDataSource.is_enabled` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_أساس_بيانات_ساورك_هيلث_تشيك` | `a_stock_mcp_server.data_sources.base.BaseDataSource.health_check` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_أساس_بيانات_ساورك_إعداد` | `a_stock_mcp_server.data_sources.base.DataSourceConfig` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ريلتيم_بريك` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_realtime_price` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ستوك_معلومات` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_stock_info` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ستوك_هيستوري` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_stock_history` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_فينانسيال_بيانات` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_financial_data` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_اكشار_ساورك_AK_شار_بيانات_ساورك_جلب_ماركيت_سوماري` | `a_stock_mcp_server.data_sources.akshare_source.AKShareDataSource.get_market_summary` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_امسح_ذاكرة_مؤقتة` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.clear_cache` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_بيانات` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_data` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_ساورك_معلومات` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_source_info` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_جلب_ينابليد_ساورسيس` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.get_enabled_sources` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_ريجيستير_ساورك` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.register_source` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_بيانات_ساورك_ماناجير_هيلث_تشيك_كل` | `a_stock_mcp_server.data_sources.source_manager.DataSourceManager.health_check_all` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير` | `a_stock_mcp_server.data_sources.source_manager.CacheManager` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_امسح` | `a_stock_mcp_server.data_sources.source_manager.CacheManager.clear` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_جلب` | `a_stock_mcp_server.data_sources.source_manager.CacheManager.get` | دالة |
| `ا_ستوك_مكب_سيرفير_بيانات_ساورسيس_ساورك_ماناجير_ذاكرة_مؤقتة_ماناجير_ضبط` | `a_stock_mcp_server.data_sources.source_manager.CacheManager.set` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_أساس_أساس_تول` | `a_stock_mcp_server.tools.base.BaseTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_أساس_أساس_تول_يكسيكوت` | `a_stock_mcp_server.tools.base.BaseTool.execute` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_ريلتيم_بريك_ريلتيم_بريك_تول` | `a_stock_mcp_server.tools.realtime_price.RealtimePriceTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_ستوك_معلومات_ستوك_معلومات_تول` | `a_stock_mcp_server.tools.stock_info.StockInfoTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_ستوك_هيستوري_ستوك_هيستوري_تول` | `a_stock_mcp_server.tools.stock_history.StockHistoryTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_فينانسيال_بيانات_فينانسيال_بيانات_تول` | `a_stock_mcp_server.tools.financial_data.FinancialDataTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تولس_ماركيت_سوماري_ماركيت_سوماري_تول` | `a_stock_mcp_server.tools.market_summary.MarketSummaryTool` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت` | `a_stock_mcp_server.test_client.AStockTestClient` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_استدعاء_تول` | `a_stock_mcp_server.test_client.AStockTestClient.call_tool` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_جلب_ساورك_معلومات` | `a_stock_mcp_server.test_client.AStockTestClient.get_source_info` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_قائمة_تولس` | `a_stock_mcp_server.test_client.AStockTestClient.list_tools` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_A_ستوك_تيست_كلينت_هيلث_تشيك` | `a_stock_mcp_server.test_client.AStockTestClient.health_check` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_ديمو_وساج` | `a_stock_mcp_server.test_client.demo_usage` | دالة |
| `ا_ستوك_مكب_سيرفير_تيست_كلينت_كويك_تيست` | `a_stock_mcp_server.test_client.quick_test` | دالة |
| `ا_ستوك_مكب_سيرفير_سيرفير_A_ستوك_MCP_سيرفير` | `a_stock_mcp_server.server.AStockMCPServer` | دالة |
| `ا_ستوك_مكب_سيرفير_سيرفير_A_ستوك_MCP_سيرفير_شغّل` | `a_stock_mcp_server.server.AStockMCPServer.run` | دالة |
| `ا_ستوك_مكب_سيرفير_سيرفير_مين` | `a_stock_mcp_server.server.main` | دالة |
| `ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ستوك_بريك` | `a_stock_mcp_server.cli_tool.query_stock_price` | دالة |
| `ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ستوك_معلومات` | `a_stock_mcp_server.cli_tool.query_stock_info` | دالة |
| `ا_ستوك_مكب_سيرفير_كلي_تول_كويري_ماركيت_سوماري` | `a_stock_mcp_server.cli_tool.query_market_summary` | دالة |
| `ا_ستوك_مكب_سيرفير_كلي_تول_مين` | `a_stock_mcp_server.cli_tool.main` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست` | `a_stock_mcp_server.local_test.AStockLocalTest` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_استدعاء_تول` | `a_stock_mcp_server.local_test.AStockLocalTest.call_tool` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ريلتيم_بريك` | `a_stock_mcp_server.local_test.AStockLocalTest.get_realtime_price` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ستوك_معلومات` | `a_stock_mcp_server.local_test.AStockLocalTest.get_stock_info` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_جلب_ماركيت_سوماري` | `a_stock_mcp_server.local_test.AStockLocalTest.get_market_summary` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_سيتوب_هاندليرس` | `a_stock_mcp_server.local_test.AStockLocalTest.setup_handlers` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_فورمات_نتيجة` | `a_stock_mcp_server.local_test.AStockLocalTest.format_result` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_A_ستوك_لوكال_تيست_قائمة_تولس` | `a_stock_mcp_server.local_test.AStockLocalTest.list_tools` | دالة |
| `ا_ستوك_مكب_سيرفير_لوكال_تيست_ديمو_وساج` | `a_stock_mcp_server.local_test.demo_usage` | دالة |
