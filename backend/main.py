from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Union
import numpy as np
import scipy.stats as stats
import sympy as sp
from sympy import symbols, diff, integrate, limit, oo, solve, Matrix
import math
import json

app = FastAPI(title="MathVision Pro API", version="1.0.0")

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据模型
class CalculationRequest(BaseModel):
    expression: str
    variables: Optional[dict] = {}

class StatisticsRequest(BaseModel):
    data: List[float]
    operation: str

class MatrixRequest(BaseModel):
    matrix: List[List[float]]
    operation: str
    matrix2: Optional[List[List[float]]] = None

class CalculusRequest(BaseModel):
    expression: str
    variable: str = 'x'
    operation: str  # 'derivative', 'integral', 'limit'
    point: Optional[float] = None
    bounds: Optional[List[float]] = None

@app.get("/")
async def root():
    return {"message": "MathVision Pro API", "version": "1.0.0"}

@app.post("/api/calculate/basic")
async def basic_calculation(request: CalculationRequest):
    """基础数学计算"""
    try:
        # 使用sympy进行符号计算
        expr = sp.sympify(request.expression)
        
        # 如果有变量值，进行数值计算
        if request.variables:
            result = float(expr.subs(request.variables))
        else:
            # 尝试数值计算
            try:
                result = float(expr.evalf())
            except:
                # 如果无法数值化，返回符号结果
                result = str(expr)
        
        return {
            "result": result,
            "expression": request.expression,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"计算错误: {str(e)}")

@app.post("/api/calculate/statistics")
async def statistics_calculation(request: StatisticsRequest):
    """统计计算"""
    try:
        data = np.array(request.data)
        
        if request.operation == "descriptive":
            result = {
                "mean": float(np.mean(data)),
                "median": float(np.median(data)),
                "std": float(np.std(data, ddof=1)),
                "var": float(np.var(data, ddof=1)),
                "min": float(np.min(data)),
                "max": float(np.max(data)),
                "q1": float(np.percentile(data, 25)),
                "q3": float(np.percentile(data, 75)),
                "skewness": float(stats.skew(data)),
                "kurtosis": float(stats.kurtosis(data))
            }
        elif request.operation == "normal_test":
            statistic, p_value = stats.normaltest(data)
            result = {
                "statistic": float(statistic),
                "p_value": float(p_value),
                "is_normal": p_value > 0.05
            }
        elif request.operation == "t_test_one_sample":
            # 单样本t检验（假设均值为0）
            statistic, p_value = stats.ttest_1samp(data, 0)
            result = {
                "statistic": float(statistic),
                "p_value": float(p_value),
                "significant": p_value < 0.05
            }
        else:
            raise ValueError(f"不支持的统计操作: {request.operation}")
        
        return {
            "result": result,
            "operation": request.operation,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"统计计算错误: {str(e)}")

@app.post("/api/calculate/matrix")
async def matrix_calculation(request: MatrixRequest):
    """矩阵计算"""
    try:
        matrix1 = Matrix(request.matrix)
        
        if request.operation == "determinant":
            result = float(matrix1.det())
        elif request.operation == "inverse":
            inv_matrix = matrix1.inv()
            result = [[float(inv_matrix[i, j]) for j in range(inv_matrix.cols)] 
                     for i in range(inv_matrix.rows)]
        elif request.operation == "transpose":
            trans_matrix = matrix1.T
            result = [[float(trans_matrix[i, j]) for j in range(trans_matrix.cols)] 
                     for i in range(trans_matrix.rows)]
        elif request.operation == "eigenvalues":
            eigenvals = matrix1.eigenvals()
            result = [complex(val).real if complex(val).imag == 0 else complex(val) 
                     for val in eigenvals.keys()]
        elif request.operation == "rank":
            result = int(matrix1.rank())
        elif request.operation == "trace":
            result = float(matrix1.trace())
        elif request.operation == "multiply" and request.matrix2:
            matrix2 = Matrix(request.matrix2)
            mult_matrix = matrix1 * matrix2
            result = [[float(mult_matrix[i, j]) for j in range(mult_matrix.cols)] 
                     for i in range(mult_matrix.rows)]
        elif request.operation == "add" and request.matrix2:
            matrix2 = Matrix(request.matrix2)
            add_matrix = matrix1 + matrix2
            result = [[float(add_matrix[i, j]) for j in range(add_matrix.cols)] 
                     for i in range(add_matrix.rows)]
        else:
            raise ValueError(f"不支持的矩阵操作: {request.operation}")
        
        return {
            "result": result,
            "operation": request.operation,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"矩阵计算错误: {str(e)}")

@app.post("/api/calculate/calculus")
async def calculus_calculation(request: CalculusRequest):
    """微积分计算"""
    try:
        x = symbols(request.variable)
        expr = sp.sympify(request.expression)
        
        if request.operation == "derivative":
            result_expr = diff(expr, x)
            result = str(result_expr)
            
            # 如果提供了点，计算该点的导数值
            if request.point is not None:
                numerical_result = float(result_expr.subs(x, request.point))
                result = {
                    "symbolic": str(result_expr),
                    "numerical": numerical_result,
                    "point": request.point
                }
                
        elif request.operation == "integral":
            if request.bounds and len(request.bounds) == 2:
                # 定积分
                result_expr = integrate(expr, (x, request.bounds[0], request.bounds[1]))
                result = {
                    "symbolic": str(result_expr),
                    "numerical": float(result_expr.evalf()),
                    "bounds": request.bounds
                }
            else:
                # 不定积分
                result_expr = integrate(expr, x)
                result = str(result_expr)
                
        elif request.operation == "limit":
            if request.point is not None:
                if request.point == float('inf'):
                    limit_point = oo
                elif request.point == float('-inf'):
                    limit_point = -oo
                else:
                    limit_point = request.point
                    
                result_expr = limit(expr, x, limit_point)
                result = str(result_expr)
            else:
                raise ValueError("极限计算需要指定点")
                
        else:
            raise ValueError(f"不支持的微积分操作: {request.operation}")
        
        return {
            "result": result,
            "operation": request.operation,
            "expression": request.expression,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"微积分计算错误: {str(e)}")

@app.post("/api/calculate/number-theory")
async def number_theory_calculation(request: CalculationRequest):
    """数论计算"""
    try:
        n = int(float(request.expression))
        operation = request.variables.get('operation', 'prime_check')
        
        if operation == "prime_check":
            result = {
                "number": n,
                "is_prime": sp.isprime(n),
                "operation": "质数判断"
            }
        elif operation == "factorization":
            factors = sp.factorint(n)
            result = {
                "number": n,
                "factors": dict(factors),
                "operation": "质因数分解"
            }
        elif operation == "gcd":
            m = int(request.variables.get('second_number', 1))
            result = {
                "numbers": [n, m],
                "gcd": int(sp.gcd(n, m)),
                "operation": "最大公约数"
            }
        elif operation == "lcm":
            m = int(request.variables.get('second_number', 1))
            result = {
                "numbers": [n, m],
                "lcm": int(sp.lcm(n, m)),
                "operation": "最小公倍数"
            }
        elif operation == "factorial":
            if n < 0:
                raise ValueError("阶乘不能计算负数")
            result = {
                "number": n,
                "factorial": int(math.factorial(n)),
                "operation": "阶乘"
            }
        elif operation == "fibonacci":
            if n < 0:
                raise ValueError("斐波那契数列索引不能为负")
            result = {
                "index": n,
                "fibonacci": int(sp.fibonacci(n)),
                "operation": "斐波那契数"
            }
        else:
            raise ValueError(f"不支持的数论操作: {operation}")
        
        return {
            "result": result,
            "success": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"数论计算错误: {str(e)}")

@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "message": "MathVision Pro API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)