<template>
  <div class="p-6">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">高等数学计算器</h2>
      <p class="text-gray-600">支持复杂函数、三角函数、指数对数等高等数学运算</p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
      <!-- 计算器主体 -->
      <div class="space-y-4">
        <!-- 表达式输入 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">数学表达式</label>
          <input
            v-model="expression"
            @keyup.enter="calculate"
            type="text"
            placeholder="输入数学表达式，如: sin(x) + cos(x)"
            class="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          <div class="mt-2 text-xs text-gray-500">
            支持变量: x, y, z | 常数: pi, e | 函数: sin, cos, tan, log, ln, sqrt, exp
          </div>
        </div>

        <!-- 变量值设置 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <label class="block text-sm font-medium text-gray-700 mb-2">变量值设置</label>
          <div class="grid grid-cols-3 gap-4">
            <div>
              <label class="block text-xs text-gray-600 mb-1">x =</label>
              <input
                v-model.number="variables.x"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">y =</label>
              <input
                v-model.number="variables.y"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
            </div>
            <div>
              <label class="block text-xs text-gray-600 mb-1">z =</label>
              <input
                v-model.number="variables.z"
                type="number"
                step="any"
                class="w-full px-2 py-1 text-sm border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-primary-500"
              />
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

        <!-- 结果显示 -->
        <div v-if="result !== null" class="bg-white border rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-2">计算结果</h3>
          <div class="bg-gray-900 text-white p-3 rounded font-mono text-lg">
            {{ result }}
          </div>
        </div>

        <!-- 错误信息 -->
        <div v-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-red-800 mb-2">错误</h3>
          <p class="text-red-600">{{ error }}</p>
        </div>

        <!-- 常用函数快捷按钮 -->
        <div class="bg-gray-50 rounded-lg p-4">
          <h3 class="text-sm font-medium text-gray-700 mb-3">常用函数</h3>
          <div class="grid grid-cols-4 gap-2">
            <button
              v-for="func in commonFunctions"
              :key="func.name"
              @click="insertFunction(func.syntax)"
              class="bg-white border border-gray-300 px-3 py-2 rounded text-sm hover:bg-gray-50 transition-colors"
              :title="func.description"
            >
              {{ func.name }}
            </button>
          </div>
        </div>
      </div>

      <!-- 右侧信息面板 -->
      <div class="space-y-6">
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
              <div class="text-sm text-gray-600 mb-1">{{ item.expression }}</div>
              <div class="font-mono">= {{ item.result }}</div>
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

        <!-- 函数说明 -->
        <div class="bg-blue-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">支持的函数</h3>
          <div class="space-y-2 text-sm">
            <div class="grid grid-cols-2 gap-4">
              <div>
                <h4 class="font-medium text-gray-800 mb-1">三角函数</h4>
                <div class="text-gray-600 space-y-1">
                  <div>sin(x), cos(x), tan(x)</div>
                  <div>asin(x), acos(x), atan(x)</div>
                  <div>sinh(x), cosh(x), tanh(x)</div>
                </div>
              </div>
              <div>
                <h4 class="font-medium text-gray-800 mb-1">指数对数</h4>
                <div class="text-gray-600 space-y-1">
                  <div>exp(x), log(x), ln(x)</div>
                  <div>sqrt(x), cbrt(x)</div>
                  <div>pow(x, y), x^y</div>
                </div>
              </div>
            </div>
            <div class="mt-3">
              <h4 class="font-medium text-gray-800 mb-1">常数</h4>
              <div class="text-gray-600">
                pi (π ≈ 3.14159), e (≈ 2.71828)
              </div>
            </div>
          </div>
        </div>

        <!-- 示例表达式 -->
        <div class="bg-green-50 rounded-lg p-4">
          <h3 class="text-lg font-semibold text-gray-900 mb-3">示例表达式</h3>
          <div class="space-y-2 text-sm">
            <div 
              v-for="example in examples"
              :key="example.expression"
              @click="useExample(example)"
              class="bg-white p-2 rounded border cursor-pointer hover:bg-gray-50 transition-colors"
            >
              <div class="font-mono text-primary-600">{{ example.expression }}</div>
              <div class="text-gray-600 text-xs">{{ example.description }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'

export default {
  name: 'AdvancedCalculator',
  setup() {
    const expression = ref('')
    const variables = reactive({ x: 0, y: 0, z: 0 })
    const result = ref(null)
    const error = ref('')
    const loading = ref(false)
    const history = ref([])

    const commonFunctions = [
      { name: 'sin', syntax: 'sin()', description: '正弦函数' },
      { name: 'cos', syntax: 'cos()', description: '余弦函数' },
      { name: 'tan', syntax: 'tan()', description: '正切函数' },
      { name: 'log', syntax: 'log()', description: '常用对数' },
      { name: 'ln', syntax: 'ln()', description: '自然对数' },
      { name: 'exp', syntax: 'exp()', description: '指数函数' },
      { name: 'sqrt', syntax: 'sqrt()', description: '平方根' },
      { name: 'abs', syntax: 'abs()', description: '绝对值' },
      { name: 'pow', syntax: 'pow(,)', description: '幂函数' },
      { name: 'asin', syntax: 'asin()', description: '反正弦' },
      { name: 'acos', syntax: 'acos()', description: '反余弦' },
      { name: 'atan', syntax: 'atan()', description: '反正切' },
      { name: 'sinh', syntax: 'sinh()', description: '双曲正弦' },
      { name: 'cosh', syntax: 'cosh()', description: '双曲余弦' },
      { name: 'tanh', syntax: 'tanh()', description: '双曲正切' },
      { name: 'pi', syntax: 'pi', description: '圆周率' }
    ]

    const examples = [
      { expression: 'sin(pi/4)', description: '计算sin(45°)' },
      { expression: 'exp(ln(x))', description: '指数对数复合函数' },
      { expression: 'sqrt(x^2 + y^2)', description: '计算向量长度' },
      { expression: 'log(10^x)', description: '对数指数运算' },
      { expression: 'sin(x)^2 + cos(x)^2', description: '三角恒等式' },
      { expression: '(1 + 1/x)^x', description: '自然常数e的定义' }
    ]

    const calculate = async () => {
      if (!expression.value.trim()) return

      loading.value = true
      error.value = ''
      result.value = null

      try {
        // 这里应该调用后端API，暂时使用前端计算
        const response = await fetch('/api/calculate/basic', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            expression: expression.value,
            variables: variables
          })
        })

        if (!response.ok) {
          throw new Error('计算服务暂不可用，使用本地计算')
        }

        const data = await response.json()
        result.value = data.result

        // 添加到历史记录
        const historyItem = {
          expression: expression.value,
          result: data.result,
          variables: { ...variables },
          timestamp: new Date().toLocaleString()
        }
        
        history.value.unshift(historyItem)
        if (history.value.length > 20) {
          history.value.pop()
        }
        
        saveHistory()
      } catch (err) {
        // 使用本地Math.js计算作为备选
        try {
          const { evaluate } = await import('mathjs')
          
          // 替换常见的数学符号
          let expr = expression.value
            .replace(/\^/g, '**')
            .replace(/pi/g, 'pi')
            .replace(/e(?![a-zA-Z])/g, 'e')
          
          const scope = {
            ...variables,
            pi: Math.PI,
            e: Math.E
          }
          
          const calcResult = evaluate(expr, scope)
          result.value = typeof calcResult === 'number' ? 
            (Math.abs(calcResult) > 1e10 || (Math.abs(calcResult) < 1e-6 && calcResult !== 0) ? 
              calcResult.toExponential(6) : 
              calcResult.toString()) : 
            calcResult.toString()

          // 添加到历史记录
          const historyItem = {
            expression: expression.value,
            result: result.value,
            variables: { ...variables },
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

    const insertFunction = (syntax) => {
      const textarea = document.querySelector('input[type="text"]')
      const start = textarea.selectionStart
      const end = textarea.selectionEnd
      
      const before = expression.value.substring(0, start)
      const after = expression.value.substring(end)
      
      expression.value = before + syntax + after
      
      // 设置光标位置
      setTimeout(() => {
        const newPos = start + syntax.indexOf(')')
        textarea.setSelectionRange(newPos, newPos)
        textarea.focus()
      }, 0)
    }

    const useExample = (example) => {
      expression.value = example.expression
    }

    const useHistoryItem = (item) => {
      expression.value = item.expression
      Object.assign(variables, item.variables)
    }

    const clearHistory = () => {
      history.value = []
      localStorage.removeItem('advanced_calculator_history')
    }

    const saveHistory = () => {
      localStorage.setItem('advanced_calculator_history', JSON.stringify(history.value))
    }

    const loadHistory = () => {
      const saved = localStorage.getItem('advanced_calculator_history')
      if (saved) {
        history.value = JSON.parse(saved)
      }
    }

    // 初始化
    loadHistory()

    return {
      expression,
      variables,
      result,
      error,
      loading,
      history,
      commonFunctions,
      examples,
      calculate,
      insertFunction,
      useExample,
      useHistoryItem,
      clearHistory
    }
  }
}
</script>