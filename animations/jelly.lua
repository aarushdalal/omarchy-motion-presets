-- Animation Preset: Bouncy Jelly & Arcade
-- Playful, springy overshoots, tactile popins and rubber-band workspace slides

hl.curve("jellyOvershoot", { type = "bezier", points = { { 0.12, 0.88 }, { 0.20, 1.12 } } })
hl.curve("bounceBack",     { type = "bezier", points = { { 0.26, 1.28 }, { 0.42, 1.00 } } })
hl.curve("quickDecel",     { type = "bezier", points = { { 0.14, 0.96 }, { 0.28, 1.00 } } })
hl.curve("squashOut",      { type = "bezier", points = { { 0.36, 0.00 }, { 0.82, 0.16 } } })

hl.animation({ leaf = "windows",          enabled = true, speed = 3.2, bezier = "jellyOvershoot" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 3.4, bezier = "bounceBack",     style = "popin 45%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.2, bezier = "squashOut",      style = "popin 55%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 3.3, bezier = "jellyOvershoot" })
hl.animation({ leaf = "layers",           enabled = true, speed = 2.9, bezier = "bounceBack" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.9, bezier = "bounceBack",     style = "popin 55%" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.9, bezier = "squashOut",      style = "fade" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.2, bezier = "quickDecel" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.6, bezier = "squashOut" })
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.2, bezier = "quickDecel" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.6, bezier = "squashOut" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.5, bezier = "jellyOvershoot" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.6, bezier = "quickDecel" })
hl.animation({ leaf = "workspaces",       enabled = true, speed = 3.6, bezier = "bounceBack",     style = "slidefade 50%" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 3.1, bezier = "bounceBack",     style = "slidevert" })
