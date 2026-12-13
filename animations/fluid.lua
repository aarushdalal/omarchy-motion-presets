-- Animation Preset: Fluid Glass & Silk
-- Buttery-smooth, organic deceleration, soft dissolves, and silky slides

hl.curve("fluidSilk", { type = "bezier", points = { { 0.16, 0.97 }, { 0.30, 1.00 } } })
hl.curve("softDecel", { type = "bezier", points = { { 0.12, 0.88 }, { 0.22, 1.00 } } })
hl.curve("softAccel", { type = "bezier", points = { { 0.32, 0.00 }, { 0.82, 0.14 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.9, bezier = "fluidSilk" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 3.1, bezier = "softDecel", style = "slidefade 25%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.0, bezier = "softAccel", style = "slidefade 25%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.9, bezier = "fluidSilk" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.8, bezier = "fluidSilk" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.6, bezier = "softDecel", style = "fade" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.8, bezier = "softAccel", style = "fade" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.2, bezier = "softDecel" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.7, bezier = "softAccel" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.2, bezier = "softDecel" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.7, bezier = "softAccel" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.3, bezier = "fluidSilk" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.3, bezier = "fluidSilk" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 3.4, bezier = "fluidSilk", style = "slidefade 45%" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.8, bezier = "fluidSilk", style = "slidefadevert 25%" })
