-- Animation Preset: Comic Flip & Gravity Drop
-- Punchy cartoon easing with top slide drop-in and gravity fall drop-out

hl.curve("punchOut",    { type = "bezier", points = { { 0.20, 1.24 }, { 0.38, 1.00 } } })
hl.curve("gravityDrop", { type = "bezier", points = { { 0.42, 0.02 }, { 0.78, 0.16 } } })
hl.curve("stageSlide",  { type = "bezier", points = { { 0.14, 0.96 }, { 0.26, 1.00 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.8, bezier = "stageSlide" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 3.1, bezier = "punchOut",    style = "slide top" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.3, bezier = "gravityDrop", style = "slide bottom" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.9, bezier = "punchOut" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.8, bezier = "punchOut" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.8, bezier = "punchOut",    style = "slide top" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 2.0, bezier = "gravityDrop", style = "slide bottom" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 1.9, bezier = "stageSlide" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.6, bezier = "gravityDrop" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 1.9, bezier = "stageSlide" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.6, bezier = "gravityDrop" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.3, bezier = "stageSlide" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.3, bezier = "stageSlide" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 3.4, bezier = "punchOut",    style = "slide" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.9, bezier = "punchOut",    style = "slidevert" })
