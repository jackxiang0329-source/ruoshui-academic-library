# 删除旧数学译著仓库前：完整归档验收

- 旧私有仓库：jackxiang0329-source/math-book-translations
- 新私有仓库：jackxiang0329-source/math_tran
- 原始主分支 SHA：29622c68b3ad863a770ca1708da4d4cf383732af
- 原始主分支文件数：720（其中图书目录714份、根部6份）
- 旧仓库原有分支：main、backup/pre-classification-2026-10-24
- 历史二进制：17份PDF、1份ZIP、1份Git bundle。其中Git bundle已独立完成迁移并验证原SHA，18份PDF/ZIP尚未迁入。
- 原来的696份图书原始文件已存在新仓库 Draft PR #40，尚未合并主分支。
- 本目录已有根部5份**文本**文件及原始Git bundle的逐SHA副本；截至当前为702/720份（696份图书原件 + 5份根部文本 + 1份bundle），其余18份PDF/ZIP仍未迁入。

## 当前结论：未满足删除条件

GitHub 连接器已成功读取、复制并按Git blob SHA验证418,700字节的Git bundle（`4b31fe4440baa6f43e6c881fff2c16d3735617de`）。**但17份PDF与1份ZIP仍超过GitHub Contents文本接口可返回的单文件大小，base64读出为空；Git blob读取发生Unicode解码错误，未能转移原数据**，也尚未恢复老仓库全部Git提交对象。Git树对象不能引用新仓库不存在的外部blob（GitHub API返回422）。绝不能在此状态下删除源仓库。

## 一次性完成原样归档（建议：GitHub Codespaces，云端执行，不占用本地存储）

1. 在[新仓库](https://github.com/jackxiang0329-source/math_tran)进入Code → Codespaces，新建或打开一个Codespace，选择分支consolidation/import-legacy-books-2026-10-26。需能读取旧私有仓库、写入新私有仓库；若凭据受限，先按GitHub登录与授权界面给予两个仓库的访问权限。
2. 在该Codespace终端执行：

   bash scripts/archive_legacy_source_to_math_tran.sh

3. 脚本以临时 bare mirror 方式克隆旧仓库，按原Git SHA验证**720份文件总数及19份关键二进制SHA/大小**，再将**全部旧仓库分支和标签**推到新仓库专用archive命名空间；不会修改新仓库main和数学译著质量门禁。对源仓库main SHA不一致、任意二进制校验不一致、远端目标分支不匹配均会中止。完成后会删除临时克隆。
4. 验收目标归档引用：
   - https://github.com/jackxiang0329-source/math_tran/tree/archive/math-book-translations/main
   - https://github.com/jackxiang0329-source/math_tran/tree/archive/math-book-translations/backup/pre-classification-2026-10-24
   两个分支的目标 commit SHA 必须与源仓库对应分支完全一致。主分支为29622c68b3ad863a770ca1708da4d4cf383732af。
5. 在目标archive分支确认以下两个代表性路径可访问：
   - 图书翻译/zorich/Mathematical Analysis I (Vladimir A. Zorich) .pdf
   - _history/贝尔科维奇_俄语翻译.bundle
   其余17份二进制由脚本逐件哈希校验。
6. 归档验收后，仍要注意**已导入的旧源码只在Draft PR #40**。建议保留该工作分支和archive分支；若一定要删除源仓库，应先确认这两个分支都存在于新仓库，并确认项目README、来源授权和内部构建资料无丢失。是否合并PR需独立遵守译著的构建/版权与数学审校要求，不应为删仓库而绕过门禁。

## 技术说明

该脚本使用Git自身的pack协议原样传输二进制对象与所有可达提交历史，不会从文本生成假PDF，不会将原著公开发布。目标命名空间为 refs/heads/archive/math-book-translations/* 与 refs/tags/legacy-math-book-translations/*，使用非强制push防止覆盖已有归档；整个过程不包含任何删除命令（临时镜像清理除外）。

## 保留的来源证据

- docs/legacy-translation-archive-2026-10-26.json：无损封存两份原始JSON（714份来源路径与SHA、14本项目和18份PDF/ZIP源库遗留），分别保留原始UTF-8、字节数和Git Blob SHA；由 scripts/verify_legacy_migration.py 恢复。
- docs/legacy-source-snapshot/root-manifest.json：独立六份根目录文件与Git SHA/大小。
- docs/legacy-source-snapshot/README.md：来源仓库的原始说明书。
- docs/legacy-source-snapshot/MIGRATION_2026-10-24.md：旧的Rudin、Berkovich整理历史。
- docs/legacy-source-snapshot/.github/workflows/：旧版工作流的档案副本（存于docs内，不运行）。
