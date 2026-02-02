import Event

def handler_collisions(player, enemies, projectiles):

    for e in enemies:
        player_rect = player.get_rect()
        if e.check_collision(player_rect):
            player.on_hit(e)
            e.on_hit(player)
            Event.emit_event("onPlayerColision")


    for p in projectiles:
        for e in enemies:
            enemy_rect = e.get_rect()
            if p.check_collision(enemy_rect):
                p.on_hit(e)
                e.on_hit(p)
