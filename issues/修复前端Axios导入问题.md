# 修复前端 Axios 导入问题

## 问题描述
前端首页空白，控制台报错：
```
request.ts:1 Uncaught SyntaxError: The requested module '/node_modules/.vite/deps/axios.js?v=21248aa2' does not provide an export named 'AxiosInstance' (at request.ts:1:50)
```

## 根本原因
`frontend/src/utils/request.ts` 中 Axios 的导入语法与当前版本不兼容，导致模块解析失败。

## 解决方案
修改 Axios 导入语法，使用类型分离导入方式。

## 执行计划
1. 修复 `request.ts` 中的 Axios 导入语法
2. 确保类型定义正确
3. 验证修复效果

## 执行状态
- [x] 创建任务记录
- [ ] 修复导入语法
- [ ] 验证修复效果