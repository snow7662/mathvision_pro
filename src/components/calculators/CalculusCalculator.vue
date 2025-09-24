<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">微积分计算器</h2>
      <p class="text-gray-600">导数、积分、极限计算，支持符号计算和数值计算</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 计算器主体 -->
      <div class="space-y-6">
        <!-- 函数输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">函数表达式</label>
          <input
            v-model="expression"
            type="text"
            placeholder="输入函数，如: x^2 + sin(x)"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <div class="mt-2 text-xs text-gray-500">
            支持: x^n, sin(x), cos(x), tan(x), exp(x), log(x), ln(x), sqrt(x)
          </div>
        </div>

        <!-- 变量选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">变量</label>
          <select
            v-model="variable"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          >
            <option value="x">x</option>
            <option value="y">y</option>
            <option value="t">t</option>
            <option value="u">u</option>
          </select>
        </div>

        <!-- 操作类型选择 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">计算类型</label>
          <div class="space-y-2">
            <label class="flex items-center">
              <input
                v-model="operation"
                type="radio"
                value="derivative"
                class="mr-2"
              />
              <span>求导数 (Derivative)</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="operation"
                type="radio"
                value="integral"
                class="mr-2"
              />
              <span>求积分 (Integral)</span>
            </label>
            <label class="flex items-center">
              <input
                v-model="operation"
                type="radio"
                value="limit"
                class="mr-2"
              />
              <span>求极限 (Limit)</span>
            </label>
          </div>
        </div>

        <!-- 参数设置 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-3">参数设置</label>
          
          <!-- 导数阶数 -->
          <div v-if="operation === 'derivative'" class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">导数阶数</label>
              <input
                v-model.number="derivativeOrder"
                type="number"
                min="1"
                max="5"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">计算点 (可选)</label>
              <input
                v-model="point"
                type="text"
                placeholder="如: 0, pi, e"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
          </div>

          <!-- 积分设置 -->
          <div v-if="operation === 'integral'" class="space-y-3">
            <div class="flex items-center space-x-2">
              <input
                v-model="isDefiniteIntegral"
                type="checkbox"
                id="definite"
              />
              <label for="definite" class="text-sm">定积分</label>
            </div>
            <div v-if="isDefiniteIntegral" class="grid grid-cols-2 gap-2">
              <div>
                <label class="block text-xs text-gray-600 mb-1">下限</label>
                <input
                  v-model="lowerBound"
                  type="text"
                  placeholder="0"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
              <div>
                <label class="block text-xs text-gray-600 mb-1">上限</label>
                <input
                  v-model="upperBound"
                  type="text"
                  placeholder="1"
                  class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
                />
              </div>
            </div>
          </div>

          <!-- 极限设置 -->
          <div v-if="operation === 'limit'" class="space-y-3">
            <div>
              <label class="block text-xs text-gray-600 mb-1">趋向点</label>
              <input
                v-model="limitPoint"
                type="text"
                placeholder="0, inf, -inf"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">方向</label>
              <select
                v-model="limitDirection"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              >
                <option value="both">双侧极限</option>
                <option value="left">左极限</option>
                <option value="right">右极限</option>
              </select>
            </div>
          </div>
        </div>

        <!-- 计算按钮 -->
        <button
          @click="calculate"
          :disabled="!expression || loading"
          class="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 disabled:bg-gray-400 transition-colors"
        >
          {{ loading ? '计算中...' : '计算' }}
        </button>
      </div>

      <!-- 结果显示 -->
      <div class="space-y-6">
        <!-- 计算结果 -->
        <div v-if="result" class="bg-white border rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-4">计算结果</h3>
          
          <div class="space-y-4">
            <!-- 符号结果 -->
            <div class="bg-gray-50 p-4 rounded">
              <h4 class="text-sm font-medium text-gray-700 mb-2">符号结果</h4>
              <div class="bg-white p-3 rounded border font-mono text-lg">
                {{ result.symbolic || result }}
              </div>
            </div>

            <!-- 数值结果 -->
            <div v-if="result.numerical !== undefined" class="bg-blue-50 p-4 rounded">
              <h4 class="text-sm font-medium text-gray-700 mb-2">数值结果</h4>
              <div class="bg-white p-3 rounded border font-mono text-lg">
                {{ formatNumber(result.numerical) }}
              </div>
              <div v-if="result.point" class="text-xs text-gray-600 mt-1">
                在点 {{ result.point }} 处的值
              </div>
            </div>

            <!-- 积分区间信息 -->
            <div v-if="result.bounds" class="bg-green-50 p-4 rounded">
              <h4 class="text-sm font-medium text-gray-700 mb-2">积分区间</h4>
              <div class="text-sm">
                从 {{ result.bounds[0] }} 到 {{ result.bounds[1] }}
              </div>
            </div>
          </div>
        </div>

        <!-- 错误信息 -->
        <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-red-800 mb-2">错误</h3>
          <p class="text-red-600">{{ error }}</p>
        </div>

        <!-- 计算历史 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">计算历史</h3>
          <div class="space-y-2 max-h-64 overflow-y-auto">
            <div 
              v-for="(item, index) in history" 
              :key="index"
              @click="useHistoryItem(item)"
              class="bg-white p-3 rounded border cursor-pointer hover:bg-gray-50 transition-colors"
            >
              <div class="text-sm text-gray-600 mb-1">
                {{ getOperationName(item.operation) }}: {{ item.expression }}
              </div>
              <div class="font-mono text-sm">{{ item.result }}</div>
            </div>
            <div v-if="history.length === 0" class="text-gray-500 text-center py-4">
              暂无计算历史
            </div>
          </div>
          <button 
            @click="clearHistory" 
            v-if="history.length > 0"
            class="mt-3 w-full bg-red-500 text-white py-2 rounded hover:bg-red-600 transition-colors"
          >
            清除历史
          </button>
        </div>

        <!-- 示例函数 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">示例函数</h3>
          <div class="space-y-2">
            <div 
              v-for="example in examples"
              :key="example.expression"
              @click="useExample(example)"
              class="bg-white p-2 rounded border cursor-pointer hover:bg-gray-50 transition-colors"
            >
              <div class="font-mono text-primary-600 text-sm">{{ example.expression }}</div>
              <div class="text-gray-600 text-xs">{{ example.description }}</div>
            </div>
          </div>
        </div>

        <!-- 微积分说明 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">功能说明</h3>
          <div class="space-y-2 text-sm text-gray-700">
            <div><strong>导数:</strong> 计算函数的导数，支持高阶导数</div>
            <div><strong>积分:</strong> 计算不定积分或定积分</div>
            <div><strong>极限:</strong> 计算函数在某点的极限值</div>
            <div><strong>符号计算:</strong> 给出精确的数学表达式</div>
            <div><strong>数值计算:</strong> 在指定点计算数值结果</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch } from 'vue'

export default {
  name: 'CalculusCalculator',
  setup() {
    const expression = ref('x^2')
    const variable = ref('x')
    const operation = ref('derivative')
    const derivativeOrder = ref(1)
    const point = ref('')
    const isDefiniteIntegral = ref(false)
    const lowerBound = ref('0')
    const upperBound = ref('1')
    const limitPoint = ref('0')
    const limitDirection = ref('both')
    const result = ref(null)
    const error = ref('')
    const loading = ref(false)
    const history = ref([])

    const examples = [
      { expression: 'x^2', description: '二次函数' },
      { expression: 'sin(x)', description: '正弦函数' },
      { expression: 'exp(x)', description: '指数函数' },
      { expression: 'ln(x)', description: '自然对数' },
      { expression: 'x^3 - 2*x^2 + x', description: '三次多项式' },
      { expression: '1/x', description: '反比例函数' },
      { expression: 'sqrt(x)', description: '平方根函数' },
      { expression: 'x*sin(x)', description: '乘积函数' }
    ]

    const calculate = async () => {
      if (!expression.value.trim()) return

      loading.value = true
      error.value = ''
      result.value = null

      try {
        const requestData = {
          expression: expression.value,
          variable: variable.value,
          operation: operation.value
        }

        // 根据操作类型添加特定参数
        if (operation.value === 'derivative' && point.value) {
          requestData.point = parsePoint(point.value)
        } else if (operation.value === 'integral' && isDefiniteIntegral.value) {
          requestData.bounds = [parsePoint(lowerBound.value), parsePoint(upperBound.value)]
        } else if (operation.value === 'limit') {
          requestData.point = parsePoint(limitPoint.value)
        }

        // 尝试调用后端API
        const response = await fetch('/api/calculate/calculus', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(requestData)
        })

        if (!response.ok) {
          throw new Error('微积分服务暂不可用，使用本地计算')
        }

        const data = await response.json()
        result.value = data.result

        // 添加到历史记录
        const historyItem = {
          expression: expression.value,
          operation: operation.value,
          result: typeof data.result === 'object' ? data.result.symbolic || JSON.stringify(data.result) : data.result,
          timestamp: new Date().toLocaleString()
        }
        
        history.value.unshift(historyItem)
        if (history.value.length > 20) {
          history.value.pop()
        }
        
        saveHistory()
      } catch (err) {
        // 使用本地简化计算作为备选
        try {
          result.value = calculateLocally()
          
          // 添加到历史记录
          const historyItem = {
            expression: expression.value,
            operation: operation.value,
            result: result.value,
            timestamp: new Date().toLocaleString()
          }
          
          history.value.unshift(historyItem)
          if (history.value.length > 20) {
            history.value.pop()
          }
          
          saveHistory()
        } catch (localErr) {
          error.value = `计算错误: ${localErr.message}`
        }
      } finally {
        loading.value = false
      }
    }

    const calculateLocally = () => {
      // 这里实现简化的本地微积分计算
      // 实际项目中应该使用更完整的符号计算库
      
      if (operation.value === 'derivative') {
        return `d/d${variable.value}(${expression.value}) = [需要符号计算库]`
      } else if (operation.value === 'integral') {
        if (isDefiniteIntegral.value) {
          return `∫[${lowerBound.value} to ${upperBound.value}] ${expression.value} d${variable.value} = [需要符号计算库]`
        } else {
          return `∫ ${expression.value} d${variable.value} = [需要符号计算库]`
        }
      } else if (operation.value === 'limit') {
        return `lim(${variable.value} → ${limitPoint.value}) ${expression.value} = [需要符号计算库]`
      }
      
      throw new Error('不支持的操作类型')
    }

    const parsePoint = (pointStr) => {
      if (!pointStr) return null
      
      const str = pointStr.toLowerCase().trim()
      if (str === 'inf' || str === 'infinity') return Infinity
      if (str === '-inf' || str === '-infinity') return -Infinity
      if (str === 'pi') return Math.PI
      if (str === 'e') return Math.E
      
      const num = parseFloat(str)
      if (isNaN(num)) throw new Error(`无效的数值: ${pointStr}`)
      
      return num
    }

    const formatNumber = (num) => {
      if (typeof num !== 'number' || isNaN(num)) return num
      
      if (Math.abs(num) > 1e10 || (Math.abs(num) < 1e-6 && num !== 0)) {
        return num.toExponential(6)
      }
      
      return num.toFixed(6)
    }

    const getOperationName = (op) => {
      const names = {
        'derivative': '导数',
        'integral': '积分',
        'limit': '极限'
      }
      return names[op] || op
    }

    const useExample = (example) => {
      expression.value = example.expression
    }

    const useHistoryItem = (item) => {
      expression.value = item.expression
      operation.value = item.operation
    }

    const clearHistory = () => {
      history.value = []
      localStorage.removeItem('calculus_calculator_history')
    }

    const saveHistory = () => {
      localStorage.setItem('calculus_calculator_history', JSON.stringify(history.value))
    }

    const loadHistory = () => {
      const saved = localStorage.getItem('calculus_calculator_history')
      if (saved) {
        history.value = JSON.parse(saved)
      }
    }

    // 监听操作类型变化，清除结果
    watch(operation, () => {
      result.value = null
      error.value = ''
    })

    // 初始化
    loadHistory()

    return {
      expression,
      variable,
      operation,
      derivativeOrder,
      point,
      isDefiniteIntegral,
      lowerBound,
      upperBound,
      limitPoint,
      limitDirection,
      result,
      error,
      loading,
      history,
      examples,
      calculate,
      formatNumber,
      getOperationName,
      useExample,
      useHistoryItem,
      clearHistory
    }
  }
}
</script>