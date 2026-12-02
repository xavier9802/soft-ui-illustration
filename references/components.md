# 组件目录（44 个注册组件）

全部通过共享 `renderBlock({type,props})` 渲染。以下默认属性仅为通用演示，不代表任何产品能力。

RC3 工作台：容器的 `children` 支持选择注册类型、添加、删除和上移/下移；其他可编辑数组支持删除及顺序调整。新增组件默认文字是演示占位，制图前须替换为截图事实；改变类型会重置其默认属性。高级 JSON 仍可用于配置未直接暴露的属性。图层和子组件的排序分别控制画布叠放与容器内内容顺序。

## 卡片 · `card`
分类：容器
```json
{
  "title": "卡片",
  "children": [
    {
      "type": "text",
      "props": {
        "text": "内容"
      }
    }
  ]
}
```

## AI 面板 · `ai-panel`
分类：容器
```json
{
  "title": "AI 面板",
  "children": [
    {
      "type": "skeleton",
      "props": {
        "count": 3
      }
    }
  ]
}
```

## 文本 · `text`
分类：基础
```json
{
  "text": "文本内容"
}
```

## 区块标题 · `heading`
分类：基础
```json
{
  "text": "区块标题"
}
```

## 高亮 · `highlight`
分类：基础
```json
{
  "text": "重点内容"
}
```

## 标签 · `tag`
分类：基础
```json
{
  "text": "标签"
}
```

## 操作按钮 · `action`
分类：基础
```json
{
  "text": "操作"
}
```

## 分割线 · `rule`
分类：基础
```json
{}
```

## 弱化信息 · `skeleton`
分类：基础
```json
{
  "count": 3
}
```

## 图标文字 · `icon`
分类：基础
```json
{
  "icon": "file",
  "text": "说明"
}
```

## 说明文字 · `note`
分类：基础
```json
{
  "text": "说明"
}
```

## 输入框 · `input`
分类：表单
```json
{
  "text": "请输入内容"
}
```

## 表单字段 · `field`
分类：表单
```json
{
  "label": "字段",
  "text": "内容"
}
```

## 表单组 · `form`
分类：表单
```json
{
  "fields": [
    {
      "label": "字段",
      "text": "内容"
    }
  ]
}
```

## 页签 · `tabs`
分类：表单
```json
{
  "items": [
    "页签一",
    "页签二"
  ],
  "active": 0
}
```

## 勾选项 · `checkbox`
分类：表单
```json
{
  "text": "选项",
  "checked": true
}
```

## 上传入口 · `upload`
分类：识别
```json
{
  "text": "上传附件"
}
```

## 缩略图 · `thumbnail`
分类：识别
```json
{
  "text": "图像占位",
  "height": 120
}
```

## 识别区域 · `scan`
分类：识别
```json
{
  "text": "识别区域",
  "height": 140
}
```

## 文档卡片 · `document`
分类：识别
```json
{
  "title": "文档",
  "children": [
    {
      "type": "skeleton",
      "props": {
        "count": 4
      }
    }
  ]
}
```

## 本地图片 · `image`
分类：识别
```json
{
  "text": "本地素材",
  "height": 160
}
```

## 审查状态 · `status`
分类：状态
```json
{
  "text": "状态",
  "state": "neutral"
}
```

## 提示信息 · `warning`
分类：状态
```json
{
  "title": "提示",
  "text": "提示内容"
}
```

## 结果条目 · `item`
分类：状态
```json
{
  "text": "条目",
  "detail": "说明"
}
```

## 标签组 · `badge-group`
分类：状态
```json
{
  "items": [
    "状态一",
    "状态二"
  ]
}
```

## 数据表格 · `table`
分类：数据
```json
{
  "columns": [
    {
      "label": "项目"
    },
    {
      "label": "结果"
    }
  ],
  "rows": [
    [
      "示例",
      "—"
    ]
  ]
}
```

## 处方表格 · `prescription-table`
分类：数据
```json
{
  "columns": [
    {
      "label": "药品名称"
    },
    {
      "label": "用法"
    },
    {
      "label": "剂量"
    }
  ],
  "rows": []
}
```

## 报告表格 · `report-table`
分类：数据
```json
{
  "columns": [
    {
      "label": "检验项目"
    },
    {
      "label": "结果"
    }
  ],
  "rows": []
}
```

## 库存表格 · `inventory-table`
分类：数据
```json
{
  "columns": [
    {
      "label": "药品名称"
    },
    {
      "label": "可用库存"
    },
    {
      "label": "推荐采购量"
    }
  ],
  "rows": []
}
```

## 指标卡 · `metric`
分类：数据
```json
{
  "label": "指标",
  "value": "—",
  "unit": "",
  "detail": ""
}
```

## 指标组 · `metrics`
分类：数据
```json
{
  "items": [
    {
      "label": "指标一",
      "value": "—"
    },
    {
      "label": "指标二",
      "value": "—"
    }
  ]
}
```

## 条形指标 · `bar`
分类：数据
```json
{
  "label": "指标",
  "value": 40,
  "text": "40%"
}
```

## 进度条 · `progress`
分类：数据
```json
{
  "value": 40,
  "text": "进度"
}
```

## 金额合计 · `amount`
分类：数据
```json
{
  "label": "合计",
  "text": "—"
}
```

## 列表 · `list`
分类：列表
```json
{
  "items": [
    {
      "label": "项目",
      "text": "—"
    }
  ]
}
```

## 时间记录 · `timeline`
分类：列表
```json
{
  "items": [
    {
      "label": "记录",
      "text": "—"
    }
  ]
}
```

## 日历网格 · `calendar`
分类：日程
```json
{
  "days": [
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28"
  ],
  "selected": 0
}
```

## 消息气泡 · `bubble`
分类：对话
```json
{
  "text": "消息内容",
  "right": false
}
```

## 录音波形 · `waveform`
分类：对话
```json
{}
```

## 信息流箭头 · `flow-arrow`
分类：构图
```json
{
  "direction": "right"
}
```

## 虚线连接器 · `connector`
分类：构图
```json
{
  "direction": "right"
}
```

## 内容组合 · `stack`
分类：构图
```json
{
  "children": [
    {
      "type": "heading",
      "props": {
        "text": "组合标题"
      }
    },
    {
      "type": "skeleton",
      "props": {
        "count": 3
      }
    }
  ]
}
```

## 双列组合 · `grid`
分类：构图
```json
{
  "children": [
    {
      "type": "item",
      "props": {
        "text": "项目一"
      }
    },
    {
      "type": "item",
      "props": {
        "text": "项目二"
      }
    }
  ]
}
```

## 图注 · `caption`
分类：基础
```json
{
  "text": "图注"
}
```
