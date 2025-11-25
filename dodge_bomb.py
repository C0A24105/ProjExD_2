import os
import random
import sys
import time
import pygame as pg


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, +5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (+5, 0), 
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数：こうかとんRectまたは爆弾Rect
    戻り値：判定結果タプル（横方向, 縦方向）
    画面内ならTrue, 画面外ならFalse    
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向のはみ出しチェック
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向のはみ出しチェック
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface) -> None:
    """
    gameover の Docstring
    
    黒い背景とGame Overの文字、こうかとん画像を5秒間表示する
    """
    black_img = pg.Surface((WIDTH, HEIGHT))  # 黒い矩形を描画
    black_img.set_alpha(200)  # Surfaceの透明度を設定

    fonto = pg.font.Font(None, 80)
    txt = fonto.render("Game Over", True, (255, 255, 255))  # 白文字のGame Over
    txt_rect = txt.get_rect(center=(550, 325))

    cry_kk = pg.image.load("fig/8.png")
    cry_rct1 = cry_kk.get_rect(center=(350, 325))  # 左のこうかとん
    cry_rct2 = cry_kk.get_rect(center=(750, 325))  # 右のこうかとん

    screen.blit(black_img, (0, 0))
    screen.blit(txt, txt_rect)
    screen.blit(cry_kk, cry_rct1)
    screen.blit(cry_kk, cry_rct2)
    pg.display.update()
    time.sleep(5)


def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    init_bb_imgs の Docstring
    
    無限に拡大，加速するのはおかしいので， 10段階程度の大きさを変えた爆弾Surfaceのリストと加速度のリストを準備する
    :rtype: tuple[list[Surface], list[int]]
    """
    bb_imgs = []
    bb_accs = [a for a in range(1, 11)]  # 加速度のリスト
    for r in range(1, 11):  # 10段で変わる大きさのリスト
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
        bb_img.set_colorkey((0, 0, 0))
        bb_imgs.append(bb_img)

    return bb_imgs, bb_accs



def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20, 20))  # 空のSurface
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 半径10の赤い円を描画
    bb_img.set_colorkey((0, 0, 0))  # 黒色を透明色に設定
    bb_rct = bb_img.get_rect()  # 爆弾Rect
    bb_rct.centerx = random.randint(0, WIDTH)  # 爆弾横座標
    bb_rct.centery = random.randint(0, HEIGHT)  # 爆弾縦座標
    vx, vy = +5, +5  # 爆弾の横速度, 縦速度
    bb_imgs, bb_accs = init_bb_imgs()
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 

        if kk_rct.colliderect(bb_rct):  # こうかとんと爆弾が衝突したら
            gameover(screen)
            return

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  # 横方向の移動量
                sum_mv[1] += mv[1]  # 縦方向の移動量
        kk_rct.move_ip(sum_mv)
        
        if check_bound(kk_rct) != (True, True):  # 画面内なら
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])  # 移動をなかったことにする
        screen.blit(kk_img, kk_rct)
                
        avx = vx * bb_accs[min(tmr // 500, 9)]
        avy = vy * bb_accs[min(tmr // 500, 9)]

        bb_img = bb_imgs[min(tmr // 500, 9)]

        # bb_rct.width = bb_img.get_width()
        # bb_rct.height = bb_img.get_height()
        bb_rct = bb_img.get_rect(center=bb_rct.center)
        bb_rct.move_ip(avx, avy)

        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1
        if not tate:  # 縦方向にはみ出ていたら
            vy *= -1
        
        screen.blit(bb_img, bb_rct)



        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
