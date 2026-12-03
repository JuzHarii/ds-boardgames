# CSC17104 – PROGRAMMING FOR DATA SCIENCE

# FINAL PROJECT

## 1. Thông tin nhóm & Phân công công việc

| STT |    Họ và tên    |   MSSV   | GitHub Username | Nhiệm vụ                   |
| :-: | :-------------: | :------: | :-------------: | :------------------------- |
|  1  |  Lê Thanh Hải   | 23127360 |    JuzHarii     | Xây dựng Notebook Skeleton |
|  2  | Ngô Quang Thắng | 23127473 |    Ganth1811    |                            |

- **Kế hoạch & Tiến độ nhóm (Trello / Google Sheets)**: [Link Trello / Google Sheets]

---

## 2. Giới thiệu bộ dữ liệu (Dataset Overview)

- **Tên bộ dữ liệu**: Board Games Dataset
- **Nguồn dữ liệu (Source & URL)**: [Kaggle - Board Games Dataset](https://www.kaggle.com/datasets/andrewmvd/board-games) (dữ liệu trích xuất từ [BoardGameGeek](https://boardgamegeek.com/))
- **Tác giả / Tổ chức phát hành**: Larisa Morozova (`@andrewmvd` trên Kaggle)
- **Giấy phép bản quyền (License)**: CC BY 4.0 (Creative Commons Attribution 4.0 International)
- **Mô tả ngắn**: Bộ dữ liệu chứa thông tin chi tiết về hơn 20.000 trò chơi board game đã được xếp hạng trên nền tảng BoardGameGeek (BGG) vào tháng 2/2021 (chỉ bao gồm các game có từ 30 lượt đánh giá trở lên). Dữ liệu gồm 14 thuộc tính: định danh (`ID`, `Name`), năm phát hành (`Year Published`), thông số người chơi (`Min Players`, `Max Players`, `Play Time`, `Min Age`), điểm số cộng đồng (`Users Rated`, `Rating Average`, `BGG Rank`, `Complexity Average`, `Owned Users`), cùng danh mục (`Domains`) và cơ chế chơi (`Mechanics`).

---

## 3. Danh sách câu hỏi nghiên cứu (Research Questions)

1. Mối liên hệ giữa độ phức tạp và điểm đánh giá của board game khác nhau đến mức nào giữa ba thập niên phát hành từ 1990 đến 2019? [Phân tích câu 1](notebooks/02_question_1.ipynb)

---

## 4. Các phát hiện chính (Key Findings)

- **Câu 1.** Trong 16.440 game có đủ hai điểm, hệ số Spearman giữa độ phức tạp và điểm đánh giá lần lượt là 0,557, 0,589 và 0,557 ở ba thập niên. Khi chỉ xét game có ít nhất 500 lượt chấm, cả ba hệ số vẫn dương và nhóm 1990 đứng đầu (0,622). [Kết quả và kiểm tra theo lượt đánh giá](notebooks/02_question_1.ipynb)

---

## 5. Hướng dẫn cài đặt và chạy đồ án (How to Run the Project)

### Bước 1: Clone repository

```bash
git clone https://github.com/[your-repo]/[project-name].git
cd [project-name]
```

### Bước 2: Tạo và kích hoạt môi trường Conda

```bash
conda env create -f environment.yml
conda activate min_ds-env
```

### Bước 3: Tải dữ liệu

- Tải file `bgg_dataset.csv` từ [Kaggle Board Games Dataset](https://www.kaggle.com/datasets/andrewmvd/board-games) và đặt vào thư mục `data/raw/` (đường dẫn: `data/raw/bgg_dataset.csv`).
- _Lưu ý_: File sử dụng dấu chấm phẩy (`;`) làm ký tự phân cách các cột và dấu phẩy (`,`) cho các số thập phân.

### Bước 4: Chạy các Notebook theo thứ tự

Mở các notebook trong Jupyter Notebook, JupyterLab hoặc VS Code và chọn kernel của môi trường `min_ds-env`. Chạy các cell từ trên xuống dưới theo thứ tự sau:

1. `notebooks/01_collection_exploration.ipynb` — thu thập và khám phá dữ liệu.
2. `notebooks/02_question_1.ipynb` — phân tích câu hỏi 1.
3. `notebooks/03_question_2.ipynb` — phân tích câu hỏi 2.
4. `notebooks/04_question_3.ipynb` — phân tích câu hỏi 3.
5. `notebooks/05_question_4_ml.ipynb` — thực hiện câu hỏi Machine Learning.
6. `notebooks/06_project_summary.ipynb` — tổng kết và phản tư sau khi hoàn thành các câu hỏi.

---

## 6. Cấu trúc thư mục (Repository Structure)

```text
.
├── README.md                           # Thông tin dự án và hướng dẫn chạy
├── environment.yml                     # Cấu hình môi trường conda
├── LLM_USAGE.md                        # Nhật ký sử dụng các công cụ LLM
├── data/
│   ├── raw/                            # Dữ liệu gốc chưa xử lý
│   └── processed/                      # Dữ liệu đã qua tiền xử lý
├── src/                                # Các Python modules tái sử dụng
│   └── __init__.py
├── notebooks/
│   ├── 01_collection_exploration.ipynb # Thu thập và khám phá dữ liệu (EDA)
│   ├── 02_question_1.ipynb             # Câu hỏi phân tích 1
│   ├── 03_question_2.ipynb             # Câu hỏi phân tích 2
│   ├── 04_question_3.ipynb             # Câu hỏi phân tích 3
│   ├── 05_question_4_ml.ipynb          # Câu hỏi Machine Learning
│   └── 06_project_summary.ipynb        # Tổng kết và phản tư
└── slides.pdf                          # Slide báo cáo thuyết trình
```
