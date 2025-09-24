<template>
  <div class="min-h-screen bg-gray-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <!-- 页面标题 -->
      <div class="mb-8">
        <h1 class="text-3xl font-bold text-gray-900 mb-2">数学计算器</h1>
        <p class="text-gray-600">选择不同的计算模块，满足各种数学计算需求</p>
      </div>

      <div class="flex flex-col lg:flex-row gap-8">
        <!-- 左侧导航菜单 -->
        <div class="lg:w-64 flex-shrink-0">
          <div class="bg-white rounded-lg shadow-sm border p-4">
            <h2 class="text-lg font-semibold text-gray-900 mb-4">计算模块</h2>
            <nav class="space-y-2">
              <router-link
                to="/calculator/basic"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/basic' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 7h6m0 10v-3m-3 3h.01M9 17h.01M9 14h.01M12 14h.01M15 11h.01M12 11h.01M9 11h.01M7 21h10a2 2 0 002-2V5a2 2 0 00-2-2H7a2 2 0 00-2 2v14a2 2 0 002 2z" />
                </svg>
                基础计算器
              </router-link>

              <router-link
                to="/calculator/advanced"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/advanced' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
                </svg>
                高等数学
              </router-link>

              <router-link
                to="/calculator/statistics"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/statistics' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
                统计计算
              </router-link>

              <router-link
                to="/calculator/calculus"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/calculus' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                </svg>
                微积分
              </router-link>

              <router-link
                to="/calculator/linear-algebra"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/linear-algebra' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4" />
                </svg>
                线性代数
              </router-link>

              <router-link
                to="/calculator/number-theory"
                class="flex items-center px-3 py-2 text-sm font-medium rounded-md transition-colors"
                :class="$route.path === '/calculator/number-theory' ? 'bg-primary-100 text-primary-700' : 'text-gray-700 hover:bg-gray-100'"
              >
                <svg class="w-4 h-4 mr-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 20l4-16m2 16l4-16M6 9h14M4 15h14" />
                </svg>
                数论计算
              </router-link>
            </nav>
          </div>
        </div>

        <!-- 右侧计算器内容区域 -->
        <div class="flex-1">
          <div class="bg-white rounded-lg shadow-sm border">
            <router-view />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Calculator'
}
</script>