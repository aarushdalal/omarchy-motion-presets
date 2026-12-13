-- ==============================================================================
-- Omarchy Signature Motion Engine
-- Signature 06: Theme Morph (Cinematic Silk Pan & 80% Workspace Sweep)
-- ==============================================================================

-- 1. Ultra-Luxurious Cinematic Spline Curves
hl.curve("morphSilk",    { type = "bezier", points = { { 0.18, 0.98 }, { 0.34, 1.00 } } })
hl.curve("morphEase",    { type = "bezier", points = { { 0.16, 0.94 }, { 0.30, 1.00 } } })
hl.curve("morphFadeOut", { type = "bezier", points = { { 0.32, 0.00 }, { 0.82, 0.14 } } })

-- 2. Window Motion Channels (Velvety 420ms glide)
hl.animation({ leaf = "windows",          enabled = true, speed = 4.2, bezier = "morphSilk" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 4.2, bezier = "morphSilk",    style = "slidefade 35%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.9, bezier = "morphFadeOut", style = "slidefade 35%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 3.8, bezier = "morphSilk" })

-- 3. Layer & Surface Channels
hl.animation({ leaf = "layers",           enabled = true, speed = 3.6, bezier = "morphSilk" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 3.8, bezier = "morphSilk",    style = "slidefade 30%" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 2.4, bezier = "morphFadeOut", style = "slidefade 30%" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.8, bezier = "morphEase" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 2.0, bezier = "morphFadeOut" })

-- 4. Fade Channels
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.8, bezier = "morphEase" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 2.0, bezier = "morphFadeOut" })
hl.animation({ leaf = "fade",             enabled = true, speed = 3.2, bezier = "morphSilk" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 3.2, bezier = "morphSilk" })

-- 5. Workspace Channels (Deep 450ms 80% slidefade - Grand Cinema Pan)
hl.animation({ leaf = "workspaces",       enabled = true, speed = 4.5, bezier = "morphSilk",    style = "slidefade 80%" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 3.9, bezier = "morphSilk",    style = "slidevert" })
