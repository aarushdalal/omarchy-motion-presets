-- Animation Preset: Velocity Ghost
-- Minimal latency holographic snap: lightning teleport popins with futuristic stealth fade

hl.curve("ghostSnap",   { type = "bezier", points = { { 0.11, 0.94 }, { 0.22, 1.015 } } })
hl.curve("ghostVanish", { type = "bezier", points = { { 0.34, 0.00 }, { 0.84, 0.14 } } })
hl.curve("ghostShift",  { type = "bezier", points = { { 0.14, 0.95 }, { 0.26, 1.00 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 1.7, bezier = "ghostShift" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 1.6, bezier = "ghostSnap",   style = "popin 100%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 1.2, bezier = "ghostVanish", style = "popin 100%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 1.7, bezier = "ghostShift" })
hl.animation({ leaf = "layers",           enabled = true, speed = 1.7, bezier = "ghostShift" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 1.6, bezier = "ghostSnap",   style = "fade" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.2, bezier = "ghostVanish", style = "fade" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 1.4, bezier = "ghostSnap" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.1, bezier = "ghostVanish" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 1.4, bezier = "ghostSnap" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.1, bezier = "ghostVanish" })
hl.animation({ leaf = "fade",             enabled = true, speed = 1.5, bezier = "ghostShift" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 1.5, bezier = "ghostShift" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 1.7, bezier = "ghostSnap",   style = "fade" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 1.6, bezier = "ghostSnap",   style = "fade" })
