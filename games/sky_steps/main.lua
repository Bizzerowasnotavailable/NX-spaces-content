-- Sky Steps game logic.
-- Collect five stars on the floating steps, then step into the goal zone on the tower.

local stars = { "star_1", "star_2", "star_3", "star_4", "star_5" }
local total = #stars
local score = 0
local lit = false

local function resetRun()
    for _, name in ipairs(stars) do
        world.set_visible(name, true)
    end
    score = 0
    world.set_visible("beacon", false)
    lit = false
end

function on_start()
    resetRun()
    game.log("sky_steps: collect 5 stars, then enter the goal zone on the tower")
end

function on_update(dt)
    for _, name in ipairs(stars) do
        if world.is_visible(name) and world.distance(name) < 1.4 then
            world.set_visible(name, false)
            score = score + 1
            game.log(string.format("sky_steps: star %d/%d", score, total))
            if score == total and not lit then
                world.set_visible("beacon", true)
                lit = true
                game.log("sky_steps: beacon lit! Climb the tower and enter the goal zone")
            end
        end
    end
end

function on_enter_zone(name)
    if name == "goal" then
        if score >= total then
            game.log("sky_steps: run complete, starting again")
            resetRun()
        else
            game.log(string.format("sky_steps: %d star(s) still missing", total - score))
        end
    end
end
