# Workflow Automation Lab｜工作流程自動化實驗室

從重複性的工作出發，學習如何讓資訊系統協助處理。

## 專案目的

大學主修公共行政，目前學習資訊管理。透過簡單實作，理解如何將人工資料整理、比對與報表製作轉化為自動化流程。

## 學習路線

| 主題 | 進度 |
| --- | --- |
| CSV 資料比對 | 第一個案例已移植 |
| 大量資料整理 | 待學習 |
| 自動報表 | 已接觸基礎輸出 |
| 批次任務 | 待學習 |
| 排程與事件觸發 | 已接觸事件觸發 |
| 測試與驗證 | 原案例已完成兩次摘要核對 |

## 案例 01｜BOM 自動比對

比較兩份模擬物料清單，找出數量與版本差異。

```mermaid
flowchart LR
    A[CSV 資料] --> B[GitHub Actions]
    B --> C[Python 比對]
    C --> D[異常報表]
    D --> E[人工核對]
```

原 [PJE 專案](https://github.com/violet720/Project-Engineer-learning) 已核對兩次摘要，一致率由 50% 變為 75%。本專案移植後尚待重新驗證。

## 如何使用

1. 開啟 Actions，選擇 BOM Check。
2. 點擊 Run workflow。
3. 在 Summary 查看結果，從 Artifacts 下載報表。

修改指定 CSV 也會觸發流程。現在的模擬資料預期一致率為 75%。

[操作說明](automation/README.md) · [原案例測試紀錄](automation/測試紀錄.md)

## 工具

Python、GitHub Actions、Excel。程式由 AI 協助建立，親自練習資料修改與結果核對。僅使用模擬資料，不上傳公司內部資料。
