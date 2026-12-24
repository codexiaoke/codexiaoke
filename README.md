# 小柯 Xiaoke

**AI 全栈开发者** · [个人网站](https://codexiaoke.com/) · [技术博客](https://codexiaoke.com/blog) · [English](https://github.com/codexiaoke/codexiaoke/blob/main/README.en.md)

我做 AI 创作工具，自己写后端服务、编排 Agent，也做网页和桌面客户端。

做视频剪辑软件时，我特别在意用户说的第二句话。第一句是「帮我做一条科普片」，第二句可能是「刚才讲正午的那几秒，加一个滑向灯塔的光点」。软件得知道你指的是哪几秒，也得把其他地方原样留着。

## [Linetest](https://github.com/codexiaoke/linetest) · 用自然语言剪视频

在时间轴上选中一段，告诉 AI 导演想怎么改。改动能直接预览，也能逐条撤销。支持 macOS 和 Windows。

<p>
  <a href="https://github.com/codexiaoke/linetest"><img width="49%" src="https://raw.githubusercontent.com/codexiaoke/linetest/1624ac6240b24d4c306d67e543f942b5e78736cd/.github/assets/workbench.jpg" alt="Linetest 工作台，时间轴选中了科普片里讲正午的一段"></a>
  <a href="https://linetest.codexiaoke.com/#showcase"><img width="49%" src="https://raw.githubusercontent.com/codexiaoke/linetest/1624ac6240b24d4c306d67e543f942b5e78736cd/.github/assets/showcase/sky-blue.jpg" alt="《为什么天空是蓝的，夕阳却是红的》中的灯塔与落日，点击查看成片"></a>
</p>

[看成片](https://linetest.codexiaoke.com/#showcase) · [下载桌面端](https://github.com/codexiaoke/linetest/releases/latest) · [本地语音识别](https://github.com/codexiaoke/linetest-asr-mcp)

## 从剧本到镜头

在示例短剧《最后一锅豆浆》里，女儿悄悄买下了母亲要转让的早餐铺。我用这个故事演示另外两款工具。

<table>
  <tr>
    <td width="50%" valign="top">
      <p><a href="https://github.com/codexiaoke/NarrativeOS"><strong>NarrativeOS</strong></a></p>
      <p><a href="https://github.com/codexiaoke/NarrativeOS"><img src="https://raw.githubusercontent.com/codexiaoke/NarrativeOS/b8cb737c74b9ecf2e3c107a382e01cb60898dccc/.github/assets/reading.jpg" alt="《最后一锅豆浆》的分集目录和开场剧本"></a></p>
      <strong>母亲第几集才知道？</strong>
      <p>记录每一集里谁知道什么。想让母亲早一集发现秘密，就能顺着人物设定找到要重看的戏。</p>
    </td>
    <td width="50%" valign="top">
      <p><a href="https://github.com/codexiaoke/SceneDock"><strong>SceneDock</strong></a></p>
      <p><a href="https://github.com/codexiaoke/SceneDock"><img src="https://raw.githubusercontent.com/codexiaoke/SceneDock/a990dfbe97ed3342ca27f4cf69d6e158f630074f/.github/assets/canvas.jpg" alt="映台画布上，早餐铺内外景、人物图和剧情便签连到一个镜头方案"></a></p>
      <strong>怎么拍出她的犹豫？</strong>
      <p>把人物和场景放上画布，保留原镜头，再试一版。车刹住了，她握着拉杆的手指一根根松开。</p>
    </td>
  </tr>
</table>

## 其他开源项目

- [Galley](https://github.com/codexiaoke/galley) · 让 Agent 查阅站内资料、撰写博客，默认由站长审稿发布。文章也能直接切换成幻灯片。
- [Tasteprint](https://github.com/codexiaoke/tasteprint) · 从喜欢的界面里提炼排版、配色和间距规则，让编程助手在项目中复用。
- [Sleeveful](https://github.com/codexiaoke/sleeveful) · macOS 菜单栏工具箱。把 Markdown 文件拖给桌宠兜兜就能读，也可以把文件暂存在它的袖子里。

## 技术栈

**后端开发**

<p>
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white" alt="PHP" />
  <img src="https://img.shields.io/badge/ThinkPHP-1E88E5?style=flat-square" alt="ThinkPHP" />
</p>

**AI 应用**

<p>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langgraph&logoColor=white" alt="LangGraph" />
  <img src="https://img.shields.io/badge/RAG-6366F1?style=flat-square" alt="RAG" />
</p>

**前端与客户端**

<p>
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Vue%203-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white" alt="Vue 3" />
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" alt="React" />
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js" />
  <img src="https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/Electron-47848F?style=flat-square&logo=electron&logoColor=white" alt="Electron" />
</p>

**数据与部署**

<p>
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" alt="MySQL" />
  <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" />
</p>

## 联系我

[掘金](https://juejin.cn/user/1137340004185052) · [X / @codexiaoke](https://x.com/codexiaoke) · [codexiaoke@126.com](mailto:codexiaoke@126.com)
