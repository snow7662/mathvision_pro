# MathVision Pro

一个基于 Vue3 + Python FastAPI 的全功能数学计算与可视化平台。

## 功能特性

### 计算模块

- **基础计算器**: 四则运算、科学函数、常数计算
- **高等数学**: 复杂表达式、三角函数、指数对数
- **统计分析**: 描述性统计、概率分布、假设检验
- **微积分**: 导数、积分、极限计算
- **线性代数**: 矩阵运算、特征值、线性方程组
- **数论**: 质数判断、因数分解、组合数学

### 可视化模块

- **函数绘图**: 一元函数、参数方程图像
- **几何绘图**: 基本几何图形绘制
- **统计图表**: 直方图、箱线图、散点图
- **3D可视化**: 三维函数曲面、3D散点图

## 技术栈

### 前端

- Vue 3.4 + Composition API
- Vue Router 4 (Hash模式)
- Pinia (状态管理)
- Element Plus (UI组件)
- Tailwind CSS (样式框架)
- Math.js (数学计算)
- D3.js, Three.js, Chart.js (可视化)

### 后端

- Python FastAPI
- NumPy, SciPy, SymPy (科学计算)
- Pandas (数据处理)
- Statsmodels, Scikit-learn (统计分析)

## 快速开始

### 环境要求

- Node.js 16+
- Python 3.8+
- 现代浏览器

### 安装依赖

#### 前端

```bash
npm install
```

#### 后端

```bash
cd backend
pip install -r requirements.txt
```

### 启动项目

#### 开发环境

```bash
# 启动前端开发服务器
npm run dev

# 启动后端服务器
cd backend
python -m uvicorn main:app --reload --port 8000
```

#### 生产环境

```bash
# 构建前端
npm run build

# 启动后端
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

## 项目结构

```
mathvision-pro/
├── src/                          # 前端源码
│   ├── components/               # Vue组件
│   │   ├── calculators/         # 计算器组件
│   │   └── visualization/       # 可视化组件
│   ├── views/                   # 页面组件
│   ├── styles/                  # 样式文件
│   └── main.js                  # 入口文件
├── backend/                     # 后端源码
│   ├── main.py                  # FastAPI应用
│   └── requirements.txt         # Python依赖
├── public/                      # 静态资源
├── dist/                        # 构建输出
└── docs/                        # 项目文档
```

## 使用说明

### 基础计算器

1. 选择"计算器" → "基础计算器"
2. 使用按钮或键盘输入表达式
3. 按等号或回车键计算结果
4. 查看计算历史记录

### 函数绘图

1. 选择"可视化" → "函数绘图"
2. 输入函数表达式（如：x^2, sin(x)）
3. 设置绘图范围
4. 点击"绘制函数"查看图像

### 统计分析

1. 选择"计算器" → "统计计算"
2. 输入数据（逗号或换行分隔）
3. 选择分析类型
4. 查看统计结果

## API 接口

### 基础计算

```
POST /api/calculate/basic
Content-Type: application/json

{
  "expression": "sin(pi/4)",
  "variables": {"x": 1}
}
```

### 统计计算

```
POST /api/calculate/statistics
Content-Type: application/json

{
  "data": [1, 2, 3, 4, 5],
  "operation": "descriptive"
}
```

### 矩阵计算

```
POST /api/calculate/matrix
Content-Type: application/json

{
  "matrix": [[1, 2], [3, 4]],
  "operation": "determinant"
}
```

## 浏览器支持

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 开发指南

### 代码规范

- 使用 2 个空格缩进
- 优先使用 Tailwind CSS
- 组件文件不超过 260 行
- 使用 Composition API

### 添加新功能

1. 在对应的 components 目录下创建组件
2. 在路由配置中添加路由
3. 如需后端支持，在 backend/main.py 中添加API
4. 更新文档

### 测试

```bash
# 运行前端测试
npm test

# 运行后端测试
cd backend
python -m pytest
```

## 部署

### Docker 部署

```bash
# 构建镜像
docker build -t mathvision-pro .

# 运行容器
docker run -p 3000:3000 -p 8000:8000 mathvision-pro
```

### 传统部署

1. 构建前端：`anpm run build`
2. 配置 Web 服务器指向 dist 目录
3. 启动后端服务：`python -m uvicorn main:app --host 0.0.0.0 --port 8000`

## 常见问题

### Q: 计算结果不准确？

A: 检查输入表达式格式，确保使用正确的数学符号。

### Q: 图像无法显示？

A: 确认函数表达式语法正确，检查绘图范围设置。

### Q: 后端API无法访问？

A: 检查后端服务是否启动，确认端口配置正确。

## 贡献指南

1. Fork 项目
2. 创建功能分支：`git checkout -b feature/new-feature`
3. 提交更改：`git commit -am 'Add new feature'`
4. 推送分支：`git push origin feature/new-feature`
5. 提交 Pull Request

## 许可证

MIT License

## 更新日志

### v1.0.0 (2024-09-24)

- 初始版本发布
- 实现所有核心计算功能
- 完成可视化模块
- 支持响应式设计

## 联系方式

如有问题或建议，请通过以下方式联系：

- 提交 Issue
- 发送邮件
- 项目讨论区

---

**MathVision Pro** - 让数学计算更简单、更直观