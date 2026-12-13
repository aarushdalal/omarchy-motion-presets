-- Animation Preset: Cyberpunk Warp 3D
-- High-speed 3D depth zoom popins, snappy exit, and vertical deck shifts

hl.curve("warpIn",    { type = "bezier", points = { { 0.12, 0.94 }, { 0.22, 1.06 } } })
hl.curve("hyperOut",  { type = "bezier", points = { { 0.36, 0.00 }, { 0.84, 0.12 } } })
hl.curve("deckShift", { type = "bezier", points = { { 0.15, 0.96 }, { 0.28, 1.00 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 2.9, bezier = "deckShift" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 2.6, bezier = "warpIn",    style = "popin 15%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 1.7, bezier = "hyperOut",  style = "popin 15%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.7, bezier = "deckShift" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.6, bezier = "deckShift" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.4, bezier = "warpIn",    style = "popin 30%" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.7, bezier = "hyperOut",  style = "popin 30%" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 1.9, bezier = "deckShift" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.5, bezier = "hyperOut" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 1.9, bezier = "deckShift" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.5, bezier = "hyperOut" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.3, bezier = "deckShift" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.3, bezier = "deckShift" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 2.9, bezier = "deckShift", style = "slidefadevert 35%" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.6, bezier = "deckShift", style = "slidefadevert 40%" })
