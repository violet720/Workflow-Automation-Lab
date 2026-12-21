# BOM 自動比對

將先前手動 Excel 比對流程轉為 Python 自動分析。使用同一組模擬資料，不連接企業 ERP，也不修改來源檔。

## 使用方式

1. 在 GitHub 專案的 Actions 分頁選 BOM Check。
2. 按 Run workflow（main 分支）。更新指定資料或程式時也會觸發。
3. 點開執行紀錄，查看 Summary，下載 Artifacts 的 bom-report。

輸出包含 bom-result.csv 和 summary.txt。初始資料預期四筆料號中兩筆一致、記憶體數量異常、電源供應器版本異常，一致率 50%；目前修正 RAM 數量後為 75%。

本機亦可使用 `python automation/bom_check.py`，測試使用 `python -m unittest discover -s automation -p 'test_*.py'`。

## 限制

僅適用於每張表中料號唯一的平面 BOM；重複料號會報錯，缺漏會標示，不自動修正。輸入欄位為 part_id、name、quantity、revision。僅比對數量與版本，不驗證正式變更核准。請勿將公司內部物料資料上傳到公開 GitHub。程式由 AI 協助建立，已親自執行並核對兩次統計摘要。現在的 ERP 模擬資料已將 RAM 數量修正為 8，預期一致率為 75%。詳見[測試紀錄](測試紀錄.md)。

本文件的既有驗證紀錄來自原 PJE 專案；本專案須重新執行確認。
