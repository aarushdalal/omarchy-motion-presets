-- ==============================================================================
-- Omarchy Signature Motion Engine
-- Signature 05: Command Ignition (Bottom Launch Thruster & Vertical Elevator)
-- ==============================================================================

-- 1. Rocket Booster Ignition Curves
hl.curve("igniteThrust", { type = "bezier", points = { { 0.11, 0.90 }, { 0.22, 1.06 } } })
hl.curve("igniteBrake",  { type = "bezier", points = { { 0.15, 0.98 }, { 0.28, 1.00 } } })
hl.curve("igniteCutoff", { type = "bezier", points = { { 0.35, 0.00 }, { 0.86, 0.12 } } })

-- 2. Window Motion Channels (Launches UPWARD from the bottom of the screen like a rocket!)
hl.animation({ leaf = "windows",          enabled = true, speed = 3.2, bezier = "igniteBrake" })
hl.animation({ leaf = "windowsIn",        enabled = true, speed = 3.3, bezier = "igniteThrust", style = "slide bottom" })
hl.animation({ leaf = "windowsOut",       enabled = true, speed = 2.3, bezier = "igniteCutoff", style = "slide bottom" })
hl.animation({ leaf = "windowsMove",      enabled = true, speed = 2.9, bezier = "igniteBrake" })

-- 3. Layer & Surface Channels
hl.animation({ leaf = "layers",           enabled = true, speed = 2.8, bezier = "igniteBrake" })
hl.animation({ leaf = "layersIn",         enabled = true, speed = 2.8, bezier = "igniteThrust", style = "slide bottom" })
hl.animation({ leaf = "layersOut",        enabled = true, speed = 2.0, bezier = "igniteCutoff", style = "slide bottom" })
hl.animation({ leaf = "fadeLayersIn",     enabled = true, speed = 2.3, bezier = "igniteBrake" })
hl.animation({ leaf = "fadeLayersOut",    enabled = true, speed = 1.6, bezier = "igniteCutoff" })

-- 4. Fade Channels
hl.animation({ leaf = "fadeIn",           enabled = true, speed = 2.3, bezier = "igniteBrake" })
hl.animation({ leaf = "fadeOut",          enabled = true, speed = 1.6, bezier = "igniteCutoff" })
hl.animation({ leaf = "fade",             enabled = true, speed = 2.5, bezier = "igniteBrake" })
hl.animation({ leaf = "fadeDim",          enabled = true, speed = 2.5, bezier = "igniteBrake" })

-- 5. Workspace Channels (VERTICAL Rocket Booster climb)
hl.animation({ leaf = "workspaces",       enabled = true, speed = 3.4, bezier = "igniteThrust", style = "slidevert" })
hl.animation({ leaf = "specialWorkspace", enabled = true, speed = 2.9, bezier = "igniteThrust", style = "slidevert" })
