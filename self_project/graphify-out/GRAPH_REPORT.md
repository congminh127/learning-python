# Graph Report - self_project  (2026-12-12)

## Corpus Check
- Corpus is ~5,520 words - fits in a single context window. You may not need a graph.

## Summary
- 69 nodes · 87 edges · 7 communities (1 shown, 6 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 11 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Project Specs & Dependencies
- DataConnector CRUD & JSON Storage
- Student & Score Domain Models
- Person Base Class
- Account & Password Hashing
- Excel Ingestion Service

## God Nodes (most connected - your core abstractions)
1. `DataConnector` - 13 edges
2. `Score` - 7 edges
3. `Student` - 7 edges
4. `Hệ thống Quản lý và Phân tích Điểm THPT` - 7 edges
5. `Xử lý dữ liệu Excel sang JSON đa học kỳ` - 7 edges
6. `Account` - 6 edges
7. `Person` - 6 edges
8. `JsonFactory` - 4 edges
9. `Phân quyền tài khoản (RBAC)` - 4 edges
10. `Dự báo sớm nguy cơ giảm sút học lực bằng Học máy` - 4 edges

## Surprising Connections (you probably didn't know these)
- `DataConnector` --uses--> `Account`  [INFERRED]
  storage/data_connector.py → models/Account.py
- `DataConnector` --uses--> `Score`  [INFERRED]
  storage/data_connector.py → models/Score.py
- `DataConnector` --uses--> `Student`  [INFERRED]
  storage/data_connector.py → models/Student.py
- `Xử lý dữ liệu Excel sang JSON đa học kỳ` --conceptually_related_to--> `openpyxl`  [INFERRED]
  Readme.md → req.txt
- `Xử lý dữ liệu Excel sang JSON đa học kỳ` --conceptually_related_to--> `pandas`  [INFERRED]
  Readme.md → req.txt

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Multi-Semester Excel (.xls/.xlsx) to JSON Ingestion & Account Provisioning** — readme_excel_json_import, req_pandas, req_openpyxl, req_xlrd, readme_student_score_json, readme_accounts_json [INFERRED 0.85]
- **Role-Based Grade Management, Visualization, and ML Academic Risk Forecasting** — readme_phan_quyen_tai_khoan, readme_teacher_role, readme_student_role, readme_bieu_do_thong_ke, readme_du_bao_hoc_luc [EXTRACTED 1.00]

## Communities (7 total, 6 thin omitted)

### Community 0 - "Project Specs & Dependencies"
Cohesion: 0.16
Nodes (14): dataset/accounts.json, Trực quan hóa phổ điểm và xu hướng học kỳ, Dự báo sớm nguy cơ giảm sút học lực bằng Học máy, Hệ thống Quản lý và Phân tích Điểm THPT, main.py, Vai trò Học sinh (student), dataset/student_score.json, Vai trò Giáo viên (teacher) (+6 more)

## Knowledge Gaps
- **6 isolated node(s):** `dataset/student_score.json`, `main.py`, `PyQt6`, `pandas`, `matplotlib` (+1 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 28 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `DataConnector` connect `DataConnector CRUD & JSON Storage` to `Package & Module Imports`, `Student & Score Domain Models`, `Account & Password Hashing`?**
  _High betweenness centrality (0.389) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `DataConnector` (e.g. with `Account` and `Score`) actually correct?**
  _`DataConnector` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `dataset/student_score.json`, `main.py`, `PyQt6` to the rest of the system?**
  _6 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Why does `Student` connect `Student & Score Domain Models` to `DataConnector CRUD & JSON Storage`, `Package & Module Imports`, `Person Base Class`?**
  _High betweenness centrality (0.214) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Score` (e.g. with `Student` and `DataConnector`) actually correct?**
  _`Score` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Person` connect `Person Base Class` to `Student & Score Domain Models`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Student` (e.g. with `Score` and `DataConnector`) actually correct?**
  _`Student` has 2 INFERRED edges - model-reasoned connections that need verification._