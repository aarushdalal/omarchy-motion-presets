-- Animation Preset: Tokyo Drift
-- High-octane kinetic drift velocity: explosive acceleration with an aerodynamic drift settle

hl.curve("driftVelocity", { type = "bezier", points = { { 0.12, 0.88 }, { 0.22, 1.035 } } })
hl.curve("driftDecel",    { type = "bezier", points = { { 0.18, 0.98 }, { 0.34, 1.00 } } })
hl.curve("driftSlide",    { type = "bezier", points = { { 0.14, 0.94 }, { 0.26, 1.02 } } })
hl.curve("driftExit",     { type = "bezier", points = { { 0.34, 0.00 }, { 0.84, 0.13 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.8, bezier = "driftVelocity" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 2.9, bezier = "driftVelocity", style = "slide left" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.0, bezier = "driftExit",     style = "slide right" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.6, bezier = "driftSlide" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.4, bezier = "driftDecel" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.3, bezier = "driftVelocity", style = "slide left" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.7, bezier = "driftExit",     style = "slide right" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 1.9, bezier = "driftDecel" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.5, bezier = "driftExit" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 1.9, bezier = "driftDecel" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.5, bezier = "driftExit" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.2, bezier = "driftDecel" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.2, bezier = "driftDecel" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 3.1, bezier = "driftSlide",    style = "slidefade 65%" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.8, bezier = "driftSlide",    style = "slidevert" })
