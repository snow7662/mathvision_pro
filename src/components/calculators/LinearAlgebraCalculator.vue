<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">线性代数计算器</h2>
      <p class="text-gray-600">矩阵运算、向量计算、特征值分解、线性方程组求解</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 矩阵输入和操作 -->
      <div class="space-y-6">
        <!-- 矩阵维度设置 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">矩阵维度</label>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-xs text-gray-600 mb-1">行数</label>
              <input
                v-model.number="rows"
                @change="initializeMatrix"
                type="number"
                min="1"
                max="6"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">列数</label>
              <input
                v-model.number="cols"
                @change="initializeMatrix"
                type="number"
                min="1"
                max="6"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>
        </div>

        <!-- 矩阵A输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <div class="flex justify-between items-center mb-3">
            <label class="text-sm font-medium text-gray-700">矩阵 A</label>
            <div class="space-x-2">
              <button
                @click="fillIdentityMatrix"
                class="text-xs bg-blue-500 text-white px-2 py-1 rounded hover:bg-blue-600 transition-colors"
              >
                单位矩阵
              </button>
              <button
                @click="fillRandomMatrix"
                class="text-xs bg-green-500 text-white px-2 py-1 rounded hover:bg-green-600 transition-colors"
              >
                随机矩阵
              </button>
              <button
                @click="clearMatrix"
                class="text-xs bg-gray-500 text-white px-2 py-1 rounded hover:bg-gray-600 transition-colors"
              >
                清空
              </button>
            </div>
          </div>
          <div class="grid gap-1" :style="{ gridTemplateColumns: `repeat(${cols}, 1fr)` }">
            <input
              v-for="(value, index) in matrixA"
              :key="index"
              v-model.number="matrixA[index]"
              type="number"
              step="any"
              class="w-full px-1 py-1 text-xs border border-gray-300 rounded text-center focus:outline-none focus:ring-1 focus:ring-primary-500"
            />
          </div>
        </div>

        <!-- 矩阵B输入（双矩阵运算时显示） -->
        <div v-if="needSecondMatrix" class="bg-gray-50 rounded-lg p-4">
          <div class="flex justify-between items-center mb-3">
            <label class="text-sm font-medium text-gray-700">矩阵 B</label>
            <div class="text-xs text-gray-500">
              {{ selectedOperation === 'multiply' ? `${cols}×${cols}` : `${rows}×${cols}` }}
            </div>
          </div>
          <div class="grid gap-1" :style="{ gridTemplateColumns: `repeat(${getMatrixBCols()}, 1fr)` }">
            <input
              v-for="(value, index) in matrixB"
              :key="index"
              v-model.number="matrixB[index]"
              type="number"
              step="any"
              class="w-full px-1 py-1 text-xs border border-gray-300 rounded text-center focus:outline-none focus:ring-1 focus:ring-primary-500"
            />
          </div>
        </div>

        <!-- 操作选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">矩阵操作</label>
          <div class="grid grid-cols-2 gap-2">
            <button
              v-for="op in matrixOperations"
              :key="op.value"
              @click="selectedOperation = op.value"
              :class="[
                'text-xs px-3 py-2 rounded border transition-colors',
                selectedOperation === op.value 
                  ? 'bg-primary-500 text-white border-primary-500' 
                  : 'bg-white text-gray-700 border-gray-300 hover:bg-gray-50'
              ]"
            >
              {{ op.name }}
            </button>
          </div>
        </div>

        <!-- 计算按钮 -->
        <button
          @click="calculate"
          :disabled="loading"
          class="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '计算中...' : '计算' }}
        </button>
      </div>

      <!-- 结果显示 -->
      <div class="space-y-6">
        <!-- 计算结果 -->
        <div v-if="result !== null" class="bg-white border rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-4">计算结果</h3>
          
          <!-- 矩阵结果 -->
          <div v-if="Array.isArray(result) && Array.isArray(result[0])" class="bg-gray-50 p-4 rounded">
            <h4 class="text-sm font-medium text-gray-700 mb-2">结果矩阵</h4>
            <div class="overflow-x-auto">
              <table class="min-w-full">
                <tbody>
                  <tr v-for="(row, i) in result" :key="i">
                    <td v-for="(cell, j) in row" :key="j" class="px-2 py-1 text-center font-mono text-sm border">
                      {{ formatNumber(cell) }}
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <!-- 数值结果 -->
          <div v-else-if="typeof result === 'number'" class="bg-blue-50 p-4 rounded">
            <h4 class="text-sm font-medium text-gray-700 mb-2">数值结果</h4>
            <div class="bg-white p-3 rounded border font-mono text-lg text-center">
              {{ formatNumber(result) }}
            </div>
          </div>

          <!-- 向量结果 -->
          <div v-else-if="Array.isArray(result)" class="bg-green-50 p-4 rounded">
            <h4 class="text-sm font-medium text-gray-700 mb-2">向量结果</h4>
            <div class="bg-white p-3 rounded border">
              <div class="flex flex-wrap gap-2">
                <span v-for="(value, index) in result" :key="index" class="font-mono text-sm bg-gray-100 px-2 py-1 rounded">
                  {{ formatNumber(value) }}
                </span>
              </div>
            </div>
          </div>

          <!-- 其他结果 -->
          <div v-else class="bg-gray-50 p-4 rounded">
            <h4 class="text-sm font-medium text-gray-700 mb-2">结果</h4>
            <div class="bg-white p-3 rounded border font-mono">
              {{ result }}
            </div>
          </div>
        </div>

        <!-- 错误信息 -->
        <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-red-800 mb-2">错误</h3>
          <p class="text-red-600">{{ error }}</p>
        </div>

        <!-- 矩阵信息 -->
        <div v-if="matrixInfo" class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">矩阵信息</h3>
          <div class="space-y-2 text-sm">
            <div><strong>维度:</strong> {{ rows }} × {{ cols }}</div>
            <div><strong>是否方阵:</strong> {{ rows === cols ? '是' : '否' }}</div>
            <div v-if="rows === cols"><strong>行列式:</strong> {{ matrixInfo.determinant }}</div>
            <div><strong>秩:</strong> {{ matrixInfo.rank }}</div>
            <div v-if="rows === cols"><strong>迹:</strong> {{ matrixInfo.trace }}</div>
          </div>
        </div>

        <!-- 操作说明 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">操作说明</h3>
          <div class="space-y-2 text-sm text-gray-700">
            <div><strong>行列式:</strong> 仅适用于方阵</div>
            <div><strong>逆矩阵:</strong> 仅适用于可逆的方阵</div>
            <div><strong>特征值:</strong> 仅适用于方阵</div>
            <div><strong>矩阵乘法:</strong> A的列数必须等于B的行数</div>
            <div><strong>矩阵加减:</strong> 两矩阵必须同型</div>
          </div>
        </div>

        <!-- 示例矩阵 -->
        <div class="bg-yellow-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">示例矩阵</h3>
          <div class="space-y-2">
            <button
              v-for="example in matrixExamples"
              :key="example.name"
              @click="loadExample(example)"
              class="block w-full text-left bg-white p-2 rounded border hover:bg-gray-50 transition-colors"
            >
              <div class="font-medium text-sm">{{ example.name }}</div>
              <div class="text-xs text-gray-600">{{ example.description }}</div>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch } from 'vue'

export default {
  name: 'LinearAlgebraCalculator',
  setup() {
    const rows = ref(3)
    const cols = ref(3)
    const matrixA = ref([])
    const matrixB = ref([])
    const selectedOperation = ref('determinant')
    const result = ref(null)
    const error = ref('')
    const loading = ref(false)

    const matrixOperations = [
      { value: 'determinant', name: '行列式', needSecond: false },
      { value: 'inverse', name: '逆矩阵', needSecond: false },
      { value: 'transpose', name: '转置', needSecond: false },
      { value: 'eigenvalues', name: '特征值', needSecond: false },
      { value: 'rank', name: '秩', needSecond: false },
      { value: 'trace', name: '迹', needSecond: false },
      { value: 'multiply', name: '矩阵乘法', needSecond: true },
      { value: 'add', name: '矩阵加法', needSecond: true }
    ]

    const matrixExamples = [
      {
        name: '2×2 单位矩阵',
        description: '对角线为1的方阵',
        rows: 2,
        cols: 2,
        matrix: [1, 0, 0, 1]
      },
      {
        name: '3×3 对称矩阵',
        description: '关于主对角线对称',
        rows: 3,
        cols: 3,
        matrix: [2, 1, 0, 1, 3, 1, 0, 1, 2]
      },
      {
        name: '旋转矩阵',
        description: '2D旋转变换矩阵',
        rows: 2,
        cols: 2,
        matrix: [0.866, -0.5, 0.5, 0.866]
      }
    ]

    const needSecondMatrix = computed(() => {
      const op = matrixOperations.find(op => op.value === selectedOperation.value)
      return op?.needSecond || false
    })

    const matrixInfo = computed(() => {
      if (matrixA.value.length === 0) return null
      
      try {
        const matrix = getMatrixFromArray(matrixA.value)
        const info = {
          rank: calculateRank(matrix),
          determinant: rows.value === cols.value ? calculateDeterminant(matrix) : 'N/A',
          trace: rows.value === cols.value ? calculateTrace(matrix) : 'N/A'
        }
        return info
      } catch {
        return null
      }
    })

    const initializeMatrix = () => {
      const sizeA = rows.value * cols.value
      matrixA.value = new Array(sizeA).fill(0)
      
      // 矩阵B的大小根据操作类型确定
      const sizeB = selectedOperation.value === 'multiply' ? cols.value * cols.value : sizeA
      matrixB.value = new Array(sizeB).fill(0)
      
      result.value = null
      error.value = ''
    }

    const getMatrixBCols = () => {
      return selectedOperation.value === 'multiply' ? cols.value : cols.value
    }

    const fillIdentityMatrix = () => {
      if (rows.value !== cols.value) {
        error.value = '单位矩阵必须是方阵'
        return
      }
      
      matrixA.value = new Array(rows.value * cols.value).fill(0)
      for (let i = 0; i < rows.value; i++) {
        matrixA.value[i * cols.value + i] = 1
      }
    }

    const fillRandomMatrix = () => {
      matrixA.value = matrixA.value.map(() => Math.floor(Math.random() * 10) - 5)
    }

    const clearMatrix = () => {
      matrixA.value = new Array(rows.value * cols.value).fill(0)
    }

    const getMatrixFromArray = (arr) => {
      const matrix = []
      for (let i = 0; i < rows.value; i++) {
        matrix[i] = []
        for (let j = 0; j < cols.value; j++) {
          matrix[i][j] = arr[i * cols.value + j] || 0
        }
      }
      return matrix
    }

    const calculate = async () => {
      loading.value = true
      error.value = ''
      result.value = null

      try {
        const requestData = {
          matrix: getMatrixFromArray(matrixA.value),
          operation: selectedOperation.value
        }

        if (needSecondMatrix.value) {
          if (selectedOperation.value === 'multiply') {
            // 矩阵乘法：B矩阵是 cols × cols
            const matrixBData = []
            for (let i = 0; i < cols.value; i++) {
              matrixBData[i] = []
              for (let j = 0; j < cols.value; j++) {
                matrixBData[i][j] = matrixB.value[i * cols.value + j] || 0
              }
            }
            requestData.matrix2 = matrixBData
          } else {
            requestData.matrix2 = getMatrixFromArray(matrixB.value)
          }
        }

        // 尝试调用后端API
        const response = await fetch('/api/calculate/matrix', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(requestData)
        })

        if (!response.ok) {
          throw new Error('矩阵计算服务暂不可用，使用本地计算')
        }

        const data = await response.json()
        result.value = data.result
      } catch (err) {
        // 使用本地计算作为备选
        try {
          result.value = calculateLocally()
        } catch (localErr) {
          error.value = `计算错误: ${localErr.message}`
        }
      } finally {
        loading.value = false
      }
    }

    const calculateLocally = () => {
      const matrix = getMatrixFromArray(matrixA.value)
      
      switch (selectedOperation.value) {
        case 'determinant':
          if (rows.value !== cols.value) {
            throw new Error('行列式只能计算方阵')
          }
          return calculateDeterminant(matrix)
          
        case 'transpose':
          return transposeMatrix(matrix)
          
        case 'rank':
          return calculateRank(matrix)
          
        case 'trace':
          if (rows.value !== cols.value) {
            throw new Error('迹只能计算方阵')
          }
          return calculateTrace(matrix)
          
        case 'inverse':
          if (rows.value !== cols.value) {
            throw new Error('逆矩阵只能计算方阵')
          }
          return calculateInverse(matrix)
          
        case 'multiply':
          let matrixBForMultiply
          if (selectedOperation.value === 'multiply') {
            // 重新构建矩阵B用于乘法
            matrixBForMultiply = []
            for (let i = 0; i < cols.value; i++) {
              matrixBForMultiply[i] = []
              for (let j = 0; j < cols.value; j++) {
                matrixBForMultiply[i][j] = matrixB.value[i * cols.value + j] || 0
              }
            }
          } else {
            matrixBForMultiply = getMatrixFromArray(matrixB.value)
          }
          return multiplyMatrices(matrix, matrixBForMultiply)
          
        case 'add':
          const matrixB2 = getMatrixFromArray(matrixB.value)
          return addMatrices(matrix, matrixB2)
          
        default:
          throw new Error('不支持的操作')
      }
    }

    const calculateDeterminant = (matrix) => {
      const n = matrix.length
      if (n === 1) return matrix[0][0]
      if (n === 2) return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
      
      let det = 0
      for (let j = 0; j < n; j++) {
        const minor = getMinor(matrix, 0, j)
        det += Math.pow(-1, j) * matrix[0][j] * calculateDeterminant(minor)
      }
      return det
    }

    const getMinor = (matrix, row, col) => {
      const n = matrix.length
      const minor = []
      for (let i = 0; i < n; i++) {
        if (i === row) continue
        const newRow = []
        for (let j = 0; j < n; j++) {
          if (j === col) continue
          newRow.push(matrix[i][j])
        }
        minor.push(newRow)
      }
      return minor
    }

    const transposeMatrix = (matrix) => {
      const result = []
      for (let j = 0; j < matrix[0].length; j++) {
        result[j] = []
        for (let i = 0; i < matrix.length; i++) {
          result[j][i] = matrix[i][j]
        }
      }
      return result
    }

    const calculateRank = (matrix) => {
      // 简化的秩计算（高斯消元法）
      const m = matrix.length
      const n = matrix[0].length
      const temp = matrix.map(row => [...row])
      
      let rank = 0
      for (let col = 0; col < n && rank < m; col++) {
        // 找到主元
        let pivot = rank
        for (let row = rank + 1; row < m; row++) {
          if (Math.abs(temp[row][col]) > Math.abs(temp[pivot][col])) {
            pivot = row
          }
        }
        
        if (Math.abs(temp[pivot][col]) < 1e-10) continue
        
        // 交换行
        if (pivot !== rank) {
          [temp[rank], temp[pivot]] = [temp[pivot], temp[rank]]
        }
        
        // 消元
        for (let row = rank + 1; row < m; row++) {
          const factor = temp[row][col] / temp[rank][col]
          for (let c = col; c < n; c++) {
            temp[row][c] -= factor * temp[rank][c]
          }
        }
        
        rank++
      }
      
      return rank
    }

    const calculateTrace = (matrix) => {
      let trace = 0
      for (let i = 0; i < matrix.length; i++) {
        trace += matrix[i][i]
      }
      return trace
    }

    const calculateInverse = (matrix) => {
      const n = matrix.length
      const det = calculateDeterminant(matrix)
      
      if (Math.abs(det) < 1e-10) {
        throw new Error('矩阵不可逆（行列式为0）')
      }
      
      if (n === 2) {
        return [
          [matrix[1][1] / det, -matrix[0][1] / det],
          [-matrix[1][0] / det, matrix[0][0] / det]
        ]
      }
      
      // 对于更大的矩阵，这里简化处理
      throw new Error('暂不支持3×3以上矩阵的逆矩阵计算')
    }

    const multiplyMatrices = (a, b) => {
      if (a[0].length !== b.length) {
        throw new Error('矩阵维度不匹配：A的列数必须等于B的行数')
      }
      
      const result = []
      for (let i = 0; i < a.length; i++) {
        result[i] = []
        for (let j = 0; j < b[0].length; j++) {
          let sum = 0
          for (let k = 0; k < a[0].length; k++) {
            sum += a[i][k] * b[k][j]
          }
          result[i][j] = sum
        }
      }
      return result
    }

    const addMatrices = (a, b) => {
      if (a.length !== b.length || a[0].length !== b[0].length) {
        throw new Error('矩阵维度不匹配：两矩阵必须同型')
      }
      
      const result = []
      for (let i = 0; i < a.length; i++) {
        result[i] = []
        for (let j = 0; j < a[0].length; j++) {
          result[i][j] = a[i][j] + b[i][j]
        }
      }
      return result
    }

    const formatNumber = (num) => {
      if (typeof num !== 'number' || isNaN(num)) return num
      
      if (Math.abs(num) > 1e6 || (Math.abs(num) < 1e-4 && num !== 0)) {
        return num.toExponential(3)
      }
      
      return num.toFixed(4)
    }

    const loadExample = (example) => {
      rows.value = example.rows
      cols.value = example.cols
      initializeMatrix()
      matrixA.value = [...example.matrix]
    }

    // 监听维度变化
    watch([rows, cols], () => {
      initializeMatrix()
    })

    // 监听操作变化
    watch(selectedOperation, () => {
      result.value = null
      error.value = ''
    })

    // 初始化
    initializeMatrix()

    return {
      rows,
      cols,
      matrixA,
      matrixB,
      selectedOperation,
      result,
      error,
      loading,
      matrixOperations,
      matrixExamples,
      needSecondMatrix,
      matrixInfo,
      initializeMatrix,
      fillIdentityMatrix,
      fillRandomMatrix,
      clearMatrix,
      calculate,
      formatNumber,
      loadExample,
      getMatrixBCols
    }
  }
}
</script>