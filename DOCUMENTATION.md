# MathVision Pro 详细说明书

## 目录
1. [系统概述](#系统概述)
2. [功能详解](#功能详解)
3. [技术架构](#技术架构)
4. [用户指南](#用户指南)
5. [开发文档](#开发文档)
6. [部署运维](#部署运维)
7. [故障排除](#故障排除)

## 系统概述

### 项目简介
MathVision Pro 是一个专业的数学计算与可视化平台，集成了从基础运算到高等数学的全方位计算功能，并提供丰富的数据可视化能力。系统采用现代Web技术栈，支持跨平台访问。

### 设计目标
- 提供准确可靠的数学计算服务
- 实现直观易用的用户界面
- 支持多种数学领域的专业需求
- 确保良好的性能和兼容性

### 系统特点
- **功能完整**: 覆盖基础到高级的数学计算需求
- **界面友好**: 采用现代化UI设计，操作简便
- **计算精确**: 使用专业数学库确保结果准确性
- **可视化强**: 支持多种图表和3D可视化
- **响应式**: 适配桌面和移动设备

## 功能详解

### 1. 基础计算器

#### 功能概述
提供日常数学计算所需的基本功能，包括四则运算、科学函数等。

#### 主要特性
- **四则运算**: 加法(+)、减法(-)、乘法(×)、除法(÷)
- **科学函数**: sin、cos、tan、log、ln、exp、sqrt等
- **常数支持**: π(pi)、e(自然常数)
- **特殊功能**: 平方(x²)、幂运算(x^y)、阶乘(n!)
- **历史记录**: 保存最近20次计算记录
- **键盘支持**: 支持数字键盘和快捷键操作

#### 使用方法
1. 点击数字和运算符按钮输入表达式
2. 使用键盘直接输入（支持数字、运算符、回车等）
3. 点击等号(=)或按回车键执行计算
4. 查看右侧历史记录面板，点击可重用历史计算

#### 支持的函数
```
基础运算: +, -, *, /, ^
三角函数: sin(x), cos(x), tan(x), asin(x), acos(x), atan(x)
双曲函数: sinh(x), cosh(x), tanh(x)
指数对数: exp(x), log(x), ln(x), sqrt(x)
其他函数: abs(x), factorial(n)
常数: pi, e
```

### 2. 高等数学计算器

#### 功能概述
处理复杂的数学表达式，支持变量替换和高级函数计算。

#### 主要特性
- **表达式解析**: 支持复杂的数学表达式输入
- **变量支持**: 可设置x、y、z变量的值
- **函数库**: 包含完整的数学函数库
- **符号计算**: 支持符号表达式处理
- **历史管理**: 保存表达式和计算结果

#### 使用方法
1. 在表达式输入框中输入数学公式
2. 设置变量x、y、z的数值（如需要）
3. 点击"计算"按钮获取结果
4. 使用快捷函数按钮快速插入常用函数

#### 表达式示例
```
基础表达式: x^2 + 2*x + 1
三角函数: sin(x) + cos(y)
复合函数: exp(ln(x)) + sqrt(x^2 + y^2)
条件表达式: abs(x - y) > 0 ? x : y
```

### 3. 统计计算器

#### 功能概述
提供全面的统计分析功能，支持描述性统计、概率分布和假设检验。

#### 主要特性
- **描述性统计**: 均值、中位数、标准差、方差、偏度、峰度
- **分布分析**: 正态分布、t分布、卡方分布等
- **假设检验**: t检验、正态性检验、方差分析
- **数据处理**: 支持多种数据输入格式
- **结果解释**: 提供统计结果的解释说明

#### 数据输入格式
```
逗号分隔: 1, 2, 3, 4, 5
空格分隔: 1 2 3 4 5
换行分隔: 
1
2
3
4
5
```

#### 统计指标说明
- **均值(Mean)**: 数据的平均值
- **中位数(Median)**: 数据排序后的中间值
- **标准差(Std Dev)**: 数据离散程度的度量
- **方差(Variance)**: 标准差的平方
- **偏度(Skewness)**: 数据分布的对称性
- **峰度(Kurtosis)**: 数据分布的尖锐程度

### 4. 微积分计算器

#### 功能概述
执行微积分相关计算，包括导数、积分和极限。

#### 主要特性
- **导数计算**: 一阶、高阶导数，支持符号和数值计算
- **积分计算**: 不定积分、定积分，支持数值积分
- **极限计算**: 函数极限、左右极限
- **多变量支持**: 支持多元函数的偏导数
- **步骤显示**: 显示计算过程和中间步骤

#### 使用说明

##### 导数计算
1. 输入函数表达式（如：x^2 + sin(x)）
2. 选择变量（通常为x）
3. 设置导数阶数（1为一阶导数）
4. 可选择在特定点计算数值导数

##### 积分计算
1. 输入被积函数
2. 选择积分变量
3. 对于定积分，设置积分上下限
4. 系统将尝试符号积分，必要时使用数值方法

##### 极限计算
1. 输入函数表达式
2. 设置趋向点（可以是数值、inf、-inf）
3. 选择极限方向（双侧、左极限、右极限）

### 5. 线性代数计算器

#### 功能概述
处理矩阵和向量相关的线性代数计算。

#### 主要特性
- **矩阵运算**: 加法、减法、乘法、转置、逆矩阵
- **行列式**: 计算方阵的行列式
- **特征值**: 计算矩阵的特征值和特征向量
- **矩阵分解**: LU分解、QR分解等
- **线性方程组**: 求解线性方程组

#### 矩阵输入方法
1. 设置矩阵维度（行数和列数）
2. 在网格中输入矩阵元素
3. 使用快捷按钮生成特殊矩阵（单位矩阵、随机矩阵）

#### 支持的运算
```
基础运算: A + B, A - B, A * B
矩阵属性: det(A), rank(A), trace(A), A^T, A^(-1)
特征分析: eigenvalues(A), eigenvectors(A)
分解: LU(A), QR(A), SVD(A)
```

### 6. 数论计算器

#### 功能概述
提供数论相关的计算功能，包括质数、因数分解、组合数学等。

#### 主要特性
- **质数判断**: 判断给定数字是否为质数
- **因数分解**: 质因数分解和所有因子列表
- **最大公约数**: 计算两个数的GCD
- **最小公倍数**: 计算两个数的LCM
- **组合数学**: 排列(P)、组合(C)、阶乘
- **数列**: 斐波那契数列、完全数等

#### 使用示例
```
质数判断: 输入 97 → 结果: 是质数
因数分解: 输入 60 → 结果: 2² × 3 × 5
最大公约数: 输入 48, 18 → 结果: 6
组合数: C(10,3) → 结果: 120
```

### 7. 函数绘图

#### 功能概述
绘制各种数学函数的图像，支持交互式操作。

#### 主要特性
- **函数类型**: 一元函数、参数方程、极坐标函数
- **绘图控制**: 设置绘图范围、网格、坐标轴
- **交互功能**: 缩放、平移、重置视图
- **导出功能**: 导出SVG格式图像
- **示例库**: 提供常用函数示例

#### 支持的函数格式
```
基础函数: x^2, x^3, sqrt(x), 1/x
三角函数: sin(x), cos(x), tan(x)
指数函数: exp(x), log(x), ln(x)
复合函数: sin(x^2), exp(-x^2), x*sin(x)
分段函数: abs(x), max(x, 0), min(x, 1)
```

#### 绘图参数
- **X范围**: 设置横坐标的最小值和最大值
- **Y范围**: 设置纵坐标的最小值和最大值
- **分辨率**: 控制绘图精度（点数）
- **样式**: 线条颜色、粗细、网格显示

### 8. 几何绘图

#### 功能概述
绘制基本几何图形，支持精确的几何构造。

#### 支持的图形
- **点**: 指定坐标的点
- **直线**: 两点确定的直线段
- **圆**: 指定圆心和半径的圆
- **矩形**: 指定位置和尺寸的矩形
- **椭圆**: 指定中心和长短轴的椭圆
- **多边形**: 自定义顶点的多边形

#### 图形属性
- **颜色**: 选择图形的颜色
- **线宽**: 设置线条粗细
- **填充**: 选择是否填充图形
- **透明度**: 设置图形透明度

#### 坐标系统
- 使用标准笛卡尔坐标系
- 原点位于画布中心
- 支持网格和坐标轴显示
- 刻度自动调整

### 9. 统计图表

#### 功能概述
根据数据生成各种统计图表，支持数据分析和展示。

#### 图表类型
- **直方图**: 显示数据分布情况
- **箱线图**: 显示数据的五数概括
- **散点图**: 显示两变量间的关系
- **折线图**: 显示数据的变化趋势
- **柱状图**: 比较不同类别的数据

#### 图表功能
- **自动缩放**: 根据数据自动调整坐标轴
- **标签显示**: 显示坐标轴标签和刻度
- **颜色配置**: 自定义图表颜色方案
- **导出功能**: 导出图表为图像文件

### 10. 3D可视化

#### 功能概述
创建三维数学图形，支持3D函数曲面和立体几何。

#### 3D图形类型
- **曲面图**: z = f(x,y) 形式的函数曲面
- **线框图**: 显示曲面的网格结构
- **参数曲面**: 参数方程定义的曲面
- **3D散点图**: 三维空间中的数据点

#### 视角控制
- **旋转角度**: 水平和垂直旋转角度
- **缩放比例**: 调整图形大小
- **视点位置**: 改变观察角度
- **实时更新**: 参数改变时实时更新图形

## 技术架构

### 系统架构图
```
┌─────────────────┐    ┌─────────────────┐
│   前端 (Vue3)    │    │  后端 (FastAPI)  │
├─────────────────┤    ├─────────────────┤
│ • 用户界面       │    │ • API 服务       │
│ • 路由管理       │◄──►│ • 数学计算       │
│ • 状态管理       │    │ • 数据处理       │
│ • 本地计算       │    │ • 统计分析       │
└─────────────────┘    └─────────────────┘
```

### 前端架构

#### 技术选型
- **Vue 3.4**: 采用Composition API，提供更好的类型支持和逻辑复用
- **Vue Router 4**: 使用Hash模式确保路由兼容性
- **Pinia**: 轻量级状态管理，替代Vuex
- **Element Plus**: 成熟的Vue3 UI组件库
- **Tailwind CSS**: 实用优先的CSS框架

#### 目录结构
```
src/
├── components/           # 可复用组件
│   ├── calculators/     # 计算器组件
│   └── visualization/   # 可视化组件
├── views/               # 页面组件
├── stores/              # Pinia状态管理
├── utils/               # 工具函数
├── styles/              # 样式文件
└── main.js             # 应用入口
```

#### 组件设计原则
- **单一职责**: 每个组件只负责一个功能
- **可复用性**: 组件设计考虑复用场景
- **响应式**: 支持不同屏幕尺寸
- **可维护性**: 代码结构清晰，注释完整

### 后端架构

#### 技术选型
- **FastAPI**: 现代Python Web框架，自动生成API文档
- **NumPy**: 数值计算基础库
- **SciPy**: 科学计算库
- **SymPy**: 符号数学库
- **Pandas**: 数据处理库

#### API设计
```python
# 基础计算API
POST /api/calculate/basic
{
  "expression": "sin(pi/4)",
  "variables": {"x": 1}
}

# 统计计算API
POST /api/calculate/statistics
{
  "data": [1, 2, 3, 4, 5],
  "operation": "descriptive"
}

# 矩阵计算API
POST /api/calculate/matrix
{
  "matrix": [[1, 2], [3, 4]],
  "operation": "determinant"
}
```

#### 错误处理
- 统一的错误响应格式
- 详细的错误信息和错误码
- 输入验证和异常捕获
- 日志记录和监控

### 数据流设计

#### 前端数据流
```
用户输入 → 组件状态 → 计算处理 → 结果显示
    ↓
本地存储 ← 历史记录 ← 计算结果
```

#### 前后端交互
```
前端请求 → API网关 → 后端处理 → 数据库查询 → 返回结果
```

### 性能优化

#### 前端优化
- **代码分割**: 使用动态导入实现路由级代码分割
- **组件懒加载**: 按需加载大型组件
- **计算缓存**: 缓存计算结果避免重复计算
- **虚拟滚动**: 处理大量数据时使用虚拟滚动

#### 后端优化
- **异步处理**: 使用async/await处理并发请求
- **计算优化**: 选择高效的数学算法
- **内存管理**: 及时释放大型数组和矩阵
- **缓存策略**: 缓存常用计算结果

## 用户指南

### 快速入门

#### 第一次使用
1. 打开浏览器访问应用地址
2. 系统会自动加载到首页
3. 点击"开始计算"进入计算器模块
4. 选择需要的计算类型开始使用

#### 界面介绍
- **顶部导航**: 包含主要功能模块入口
- **左侧菜单**: 显示当前模块的子功能
- **主要区域**: 计算输入和结果显示
- **右侧面板**: 历史记录、帮助信息等

### 常用操作

#### 基础计算
```
示例1: 计算 2 + 3 × 4
操作: 点击 2 → + → 3 → × → 4 → =
结果: 14

示例2: 计算 sin(π/4)
操作: 点击 sin → ( → π → ÷ → 4 → ) → =
结果: 0.7071067811865476
```

#### 函数绘图
```
示例1: 绘制 y = x²
1. 进入"可视化" → "函数绘图"
2. 输入表达式: x^2
3. 设置范围: x(-5, 5), y(-1, 25)
4. 点击"绘制函数"

示例2: 绘制正弦函数
1. 输入表达式: sin(x)
2. 设置范围: x(-2π, 2π), y(-1.5, 1.5)
3. 启用网格显示
4. 点击"绘制函数"
```

#### 统计分析
```
示例: 分析考试成绩
数据: 85, 92, 78, 96, 88, 73, 91, 84, 79, 95
操作:
1. 进入"计算器" → "统计计算"
2. 输入数据（逗号分隔）
3. 选择"描述性统计"
4. 点击"开始分析"
结果: 均值=86.1, 标准差=7.2, 中位数=86.5
```

### 高级功能

#### 自定义函数
用户可以定义复杂的数学函数：
```
f(x) = x³ - 3x² + 2x - 1
g(x,y) = sin(x) × cos(y)
h(t) = e^(-t) × sin(2πt)
```

#### 批量计算
支持批量处理多个计算任务：
1. 准备计算列表
2. 使用脚本模式执行
3. 导出结果到文件

#### 数据导入导出
- **导入**: 支持CSV、TXT格式数据导入
- **导出**: 支持计算结果和图表导出
- **格式**: JSON、CSV、SVG、PNG等格式

### 快捷键

#### 全局快捷键
- `Ctrl + /`: 显示帮助
- `Ctrl + H`: 显示/隐藏历史记录
- `Ctrl + R`: 重置当前计算
- `Esc`: 取消当前操作

#### 计算器快捷键
- `0-9`: 数字输入
- `+ - * /`: 基本运算符
- `Enter`: 执行计算
- `Backspace`: 删除最后输入
- `C`: 清除当前输入

## 开发文档

### 环境搭建

#### 开发环境要求
- Node.js 16.0+
- Python 3.8+
- Git 2.0+
- 现代代码编辑器（推荐VS Code）

#### 项目初始化
```bash
# 克隆项目
git clone <repository-url>
cd mathvision-pro

# 安装前端依赖
anpm install

# 安装后端依赖
cd backend
pip install -r requirements.txt
```

#### 开发服务器启动
```bash
# 启动前端开发服务器
anpm run dev

# 启动后端开发服务器
cd backend
python -m uvicorn main:app --reload --port 8000
```

### 代码规范

#### 前端代码规范
```javascript
// 组件命名：使用PascalCase
export default {
  name: 'BasicCalculator'
}

// 变量命名：使用camelCase
const calculationResult = ref(0)
const isLoading = ref(false)

// 常量命名：使用UPPER_SNAKE_CASE
const MAX_HISTORY_ITEMS = 20
const DEFAULT_PRECISION = 10

// 函数命名：动词开头，描述性强
const calculateExpression = () => {}
const formatNumber = (num) => {}
const validateInput = (input) => {}
```

#### 后端代码规范
```python
# 函数命名：使用snake_case
def calculate_basic_expression(expression: str) -> float:
    pass

def validate_matrix_input(matrix: List[List[float]]) -> bool:
    pass

# 类命名：使用PascalCase
class CalculationRequest(BaseModel):
    expression: str
    variables: Optional[Dict[str, float]] = {}

# 常量命名：使用UPPER_SNAKE_CASE
MAX_MATRIX_SIZE = 100
DEFAULT_PRECISION = 1e-10
```

### 组件开发

#### 创建新的计算器组件
```vue
<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">组件标题</h2>
      <p class="text-gray-600">组件描述</p>
    </div>
    
    <!-- 组件内容 -->
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'NewCalculator',
  setup() {
    // 响应式数据
    const inputValue = ref('')
    const result = ref(null)
    
    // 计算属性
    const isValid = computed(() => {
      return inputValue.value.length > 0
    })
    
    // 方法
    const calculate = () => {
      // 计算逻辑
    }
    
    return {
      inputValue,
      result,
      isValid,
      calculate
    }
  }
}
</script>
```

#### 添加路由
```javascript
// src/main.js
const routes = [
  // ... 现有路由
  {
    path: '/calculator/new',
    name: 'NewCalculator',
    component: () => import('./components/calculators/NewCalculator.vue')
  }
]
```

### API开发

#### 添加新的API端点
```python
# backend/main.py
@app.post("/api/calculate/new")
async def new_calculation(request: NewCalculationRequest):
    """新计算功能的API端点"""
    try:
        # 输入验证
        if not request.data:
            raise HTTPException(status_code=400, detail="数据不能为空")
        
        # 执行计算
        result = perform_new_calculation(request.data)
        
        return {
            "result": result,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"计算错误: {str(e)}")

# 请求模型
class NewCalculationRequest(BaseModel):
    data: List[float]
    options: Optional[Dict[str, Any]] = {}
```

### 测试

#### 前端测试
```javascript
// tests/components/BasicCalculator.test.js
import { mount } from '@vue/test-utils'
import BasicCalculator from '@/components/calculators/BasicCalculator.vue'

describe('BasicCalculator', () => {
  test('计算基础表达式', async () => {
    const wrapper = mount(BasicCalculator)
    
    // 模拟用户输入
    await wrapper.find('input').setValue('2 + 3')
    await wrapper.find('button[type="submit"]').trigger('click')
    
    // 验证结果
    expect(wrapper.find('.result').text()).toBe('5')
  })
})
```

#### 后端测试
```python
# tests/test_api.py
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_basic_calculation():
    response = client.post(
        "/api/calculate/basic",
        json={"expression": "2 + 3", "variables": {}}
    )
    assert response.status_code == 200
    assert response.json()["result"] == 5
```

## 部署运维

### 生产环境部署

#### 前端构建
```bash
# 安装依赖
anpm install

# 构建生产版本
anpm run build

# 构建结果在 dist/ 目录
```

#### 后端部署
```bash
# 安装生产依赖
pip install -r requirements.txt

# 启动生产服务器
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

#### Nginx配置
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    # 前端静态文件
    location / {
        root /path/to/dist;
        try_files $uri $uri/ /index.html;
    }
    
    # 后端API代理
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Docker部署

#### Dockerfile
```dockerfile
# 前端构建阶段
FROM node:16-alpine as frontend-build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# 后端运行阶段
FROM python:3.9-slim
WORKDIR /app

# 安装Python依赖
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

# 复制后端代码
COPY backend/ .

# 复制前端构建结果
COPY --from=frontend-build /app/dist ./static

# 启动服务
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### docker-compose.yml
```yaml
version: '3.8'
services:
  mathvision-pro:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENV=production
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
```

### 监控和日志

#### 应用监控
- 使用Prometheus收集指标
- Grafana可视化监控数据
- 设置关键指标告警

#### 日志管理
```python
# 配置日志
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

### 性能优化

#### 前端优化
- 启用Gzip压缩
- 配置CDN加速
- 使用浏览器缓存
- 代码分割和懒加载

#### 后端优化
- 使用连接池
- 实现结果缓存
- 异步处理长时间计算
- 数据库查询优化

## 故障排除

### 常见问题

#### 前端问题

**问题1: 页面加载缓慢**
```
原因: 资源文件过大或网络问题
解决: 
1. 检查网络连接
2. 清除浏览器缓存
3. 使用开发者工具检查资源加载
```

**问题2: 计算结果不正确**
```
原因: 输入格式错误或精度问题
解决:
1. 检查表达式语法
2. 确认变量值设置
3. 查看浏览器控制台错误信息
```

**问题3: 图表无法显示**
```
原因: 数据格式错误或浏览器兼容性
解决:
1. 检查输入数据格式
2. 更新浏览器到最新版本
3. 检查JavaScript错误
```

#### 后端问题

**问题1: API请求失败**
```
原因: 服务器未启动或端口被占用
解决:
1. 检查后端服务状态
2. 确认端口配置正确
3. 查看服务器日志
```

**问题2: 计算超时**
```
原因: 计算复杂度过高
解决:
1. 简化计算表达式
2. 减少数据量
3. 增加服务器超时时间
```

**问题3: 内存不足**
```
原因: 处理大型矩阵或数据集
解决:
1. 增加服务器内存
2. 优化算法实现
3. 分批处理数据
```

### 调试技巧

#### 前端调试
```javascript
// 启用Vue开发者工具
Vue.config.devtools = true

// 添加调试日志
console.log('计算输入:', expression)
console.log('计算结果:', result)

// 使用断点调试
debugger;
```

#### 后端调试
```python
# 启用详细日志
import logging
logging.basicConfig(level=logging.DEBUG)

# 添加调试信息
logger.debug(f"接收到请求: {request}")
logger.debug(f"计算结果: {result}")

# 使用pdb调试
import pdb; pdb.set_trace()
```

### 错误代码对照表

| 错误代码 | 错误描述 | 解决方案 |
|---------|---------|---------|
| E001 | 表达式语法错误 | 检查数学表达式格式 |
| E002 | 变量未定义 | 设置所需变量的值 |
| E003 | 除零错误 | 避免除数为零的情况 |
| E004 | 矩阵维度不匹配 | 检查矩阵运算的维度要求 |
| E005 | 数据格式错误 | 确认输入数据格式正确 |
| E006 | 计算超时 | 简化计算或增加超时时间 |
| E007 | 内存不足 | 减少数据量或增加内存 |
| E008 | 网络连接错误 | 检查网络连接状态 |

### 联系支持

如果遇到无法解决的问题，可以通过以下方式获取帮助：

1. **查看文档**: 仔细阅读相关功能的使用说明
2. **搜索问题**: 在项目Issues中搜索类似问题
3. **提交Issue**: 详细描述问题和复现步骤
4. **社区讨论**: 参与项目讨论区的交流

---

本文档将持续更新，以反映系统的最新功能和改进。如有任何疑问或建议，欢迎反馈。