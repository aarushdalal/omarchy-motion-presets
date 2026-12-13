-- ==============================================================================
-- Omarchy Signature Motion Engine
-- Signature 08: Workspace Parallax (410ms Full Desk Slide & Depth Zoom)
-- ==============================================================================

-- 1. Heavy Planar Desk Curves
hl.curve("parallaxGlide",  { type = "bezier", points = { { 0.12, 0.94 }, { 0.24, 1.015 } } })
hl.curve("parallaxSettle", { type = "bezier", points = { { 0.16, 0.98 }, { 0.30, 1.00 } } })
hl.curve("parallaxExit",   { type = "bezier", points = { { 0.32, 0.00 }, { 0.84, 0.14 } } })

-- 2. Window Motion Channels (Depth zoom popin from 45%)
hl.animation({ leaf = "windows",          enabled = true, speed = 3.0, bezier = "parallaxSettle" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 3.0, bezier = "parallaxGlide",  style = "popin 45%" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.0, bezier = "parallaxExit",   style = "popin 45%" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.7, bezier = "parallaxSettle" })

-- 3. Layer & Surface Channels
hl.animation({ leaf = "layers",           enabled = true, speed = 2.6, bezier = "parallaxSettle" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.8, bezier = "parallaxGlide",  style = "popin 55%" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 1.7, bezier = "parallaxExit",   style = "fade" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.2, bezier = "parallaxSettle" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.5, bezier = "parallaxExit" })

-- 4. Fade Channels
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.2, bezier = "parallaxSettle" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.5, bezier = "parallaxExit" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.6, bezier = "parallaxSettle" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.6, bezier = "parallaxSettle" })

-- 5. Workspace Channels (Weighted 410ms physical desk slide)
hl.animation({ leaf = "workspaces",       enabled = true, speed = 4.1, bezier = "parallaxGlide",  style = "slide" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 3.3, bezier = "parallaxGlide",  style = "slidevert" })
