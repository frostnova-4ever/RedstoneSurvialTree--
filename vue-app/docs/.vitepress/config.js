import { defineConfig } from 'vitepress'
import fs from 'fs'
import path from 'path'

// 读取并解析 data.json 以构建侧边栏
const dataPath = path.resolve(__dirname, '../../public/data.json')
let sidebar = []

try {
    const fileContent = fs.readFileSync(dataPath, 'utf-8')
    const data = JSON.parse(fileContent)

    function buildSidebar(node) {
        const item = {
            text: node.name,
            collapsed: true // 默认折叠
        }

        // 处理链接
        if (node.url && node.url !== '#') {
            item.link = node.url
        } else {
            // 默认链接到同名 md 文件
            // VitePress 需要相对路径，例如 /刷铁机
            item.link = `/${node.name}`
        }

        if (node.children && node.children.length > 0) {
            item.items = node.children.map(buildSidebar)
        }

        // 如果是叶子节点（没有子项），移除 items 和 collapsed
        if (!item.items || item.items.length === 0) {
            delete item.items
            delete item.collapsed
        }

        return item
    }

    // data.json 的根节点本身也是一个层级，我们通常希望左侧侧边栏展示它的子级
    // 如果根节点有 children，则用 children 作为侧边栏的第一级分类
    if (data.children) {
        sidebar = data.children.map(buildSidebar)
    } else {
        // 如果只有根节点，就只放一个
        sidebar = [buildSidebar(data)]
    }

    // 确保根节点自身也能被访问（可选，如果需要的话）
    // 这里我们假设侧边栏就是为了导航子内容的

} catch (e) {
    console.error('Error reading data.json for sidebar configuration:', e)
}

export default defineConfig({
    title: "Minecraft 生电科技树",
    description: "Minecraft Technical Survival Tree Documentation",
    // 设置基础路径以适配 Vite 代理
    base: '/docs/',
    // 设置文档源目录为 docs 文件夹
    srcDir: '.',

    themeConfig: {
        nav: [
            { text: '首页', link: '/' },
            { text: 'GitHub', link: 'https://github.com/your-repo' }
        ],

        sidebar: sidebar,

        socialLinks: [
            { icon: 'github', link: 'https://github.com/vuejs/vitepress' }
        ],

        footer: {
            message: 'Released under the MIT License.',
            copyright: 'Copyright © 2026'
        },

        docFooter: {
            prev: '之前',
            next: '接下来'
        },

        outline: {
            label: '页面导航'
        },

        search: {
            provider: 'local'
        }
    }
})