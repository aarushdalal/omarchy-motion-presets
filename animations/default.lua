-- Animation Preset: Classic Omarchy Default
-- Balanced modern animations

hl.curve("fluid",       { type = "bezier", points = { { 0.16, 0.97 }, { 0.30, 1.00 } } })
hl.curve("easeOutBack", { type = "bezier", points = { { 0.24, 1.18 }, { 0.42, 1.00 } } })
hl.curve("md3Decel",    { type = "bezier", points = { { 0.12, 0.88 }, { 0.22, 1.00 } } })
hl.curve("md3Accel",    { type = "bezier", points = { { 0.32, 0.00 }, { 0.82, 0.14 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.8, bezier = "fluid" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 2.9, bezier = "easeOutBack", style = "popin 75%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.0, bezier = "md3Accel",    style = "popin 75%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.8, bezier = "fluid" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.7, bezier = "fluid" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.6, bezier = "md3Decel",    style = "fade" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.8, bezier = "md3Accel",    style = "fade" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 1.8, bezier = "md3Decel" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.4, bezier = "md3Accel" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.2, bezier = "md3Decel" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.8, bezier = "md3Accel" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.3, bezier = "fluid" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.3, bezier = "fluid" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 2.9, bezier = "fluid",       style = "slide" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.8, bezier = "fluid",       style = "slidevert" })
