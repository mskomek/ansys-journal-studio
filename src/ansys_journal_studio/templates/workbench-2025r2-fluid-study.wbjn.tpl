# encoding: utf-8
# Ansys Workbench 2025 R2 fluid study starter template
SetScriptVersion(Version="25.2.212")
template = GetTemplate(TemplateName="Fluid Flow")
system = template.CreateSystem()
Update()
Save(FilePath="fluid-study.wbpj", Overwrite=True)
