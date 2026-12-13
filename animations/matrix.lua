-- Animation Preset: Matrix Digital Elevator
-- Cyber elevator vertical slides with digital snap popins

hl.curve("matrixDecel", { type = "bezier", points = { { 0.14, 0.92 }, { 0.26, 1.00 } } })
hl.curve("matrixDrop",  { type = "bezier", points = { { 0.34, 0.00 }, { 0.82, 0.14 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.7, bezier = "matrixDecel" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 2.8, bezier = "matrixDecel", style = "slide top" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.0, bezier = "matrixDrop",  style = "slide bottom" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.6, bezier = "matrixDecel" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.4, bezier = "matrixDecel" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.4, bezier = "matrixDecel", style = "slide top" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.7, bezier = "matrixDrop",  style = "slide bottom" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.0, bezier = "matrixDecel" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.6, bezier = "matrixDrop" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.0, bezier = "matrixDecel" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.6, bezier = "matrixDrop" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.2, bezier = "matrixDecel" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.2, bezier = "matrixDecel" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 2.8, bezier = "matrixDecel", style = "slidevert" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.6, bezier = "matrixDecel", style = "slidevert" })
