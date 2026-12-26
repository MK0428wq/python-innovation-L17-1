import pyxel

# 画面サイズ
W = 160
H = 120
#i
# 左のパドル
pad1_x = 5
pad1_y = 50
pad1_w = 4
pad1_h = 20

# 右のパドル
pad2_x = 151
pad2_y = 50
pad2_w = 4
pad2_h = 20

# ボール
ball_x = 80
ball_y = 60
vx = 3
vy = 3

# 卓球台
dai_x = 0
dai_y = 10
dai_w = 160
dai_h = 100

#スコア
score = 0


def update():
    global pad1_y, pad2_y
    global ball_x, ball_y, vx, vy
    global score
    # 左プレイヤー
    if pyxel.btn(pyxel.KEY_W):
        pad1_y -= 2
    if pyxel.btn(pyxel.KEY_S):
        pad1_y += 2

    # 右プレイヤー
    if pyxel.btn(pyxel.KEY_UP):
        pad2_y -= 2
    if pyxel.btn(pyxel.KEY_DOWN):
        pad2_y += 2

    # パドルが画面から出ないようにする
    pad1_y = max(10, min(90, pad1_y))
    pad2_y = max(10, min(90, pad2_y))

    # ボール移動
    ball_x += vx
    ball_y += vy

    # 上下の壁
    if ball_y <= 10 or ball_y >= 107:
        vy = -vy

    # 左パドルとの当たり判定
    if (pad1_x <= ball_x <= pad1_x + pad1_w and
        pad1_y <= ball_y <= pad1_y + pad1_h):
        vx = abs(vx)

    # 右パドルとの当たり判定
    if (pad2_x <= ball_x + 3 <= pad2_x + pad2_w and
        pad2_y <= ball_y <= pad2_y + pad2_h):
        vx = -abs(vx)

    # 左右の端に到達したらボールを戻す
    if ball_x < 0 or ball_x > W:
        ball_x = 80
        ball_y = 60
        vx = -vx

    #スコア2
    if (pad2_x <= ball_x + 3 <= pad2_x + pad2_w and
        pad2_y <= ball_y <= pad2_y + pad2_h):
        score +=1
    #スコア3
    if (pad1_x <= ball_x <= pad1_x + pad1_w and
        pad1_y <= ball_y <= pad1_y + pad1_h):
        score +=1
    #スコア戻し
    if ball_x < 0 or ball_x > W:

        score =0


def draw():
    pyxel.cls(0)
    global score

    # スコア表示
    pyxel.text(70, 5, f"Score: {score}", 7)

    # スコア表示(0点になった場合)
    if score == 0:
        pyxel.text(70, 5, f"Score: {score}", 7)
    # 卓球台
    pyxel.rect(dai_x, dai_y, dai_w, dai_h, 11)

    # 台の外枠
    pyxel.rectb(dai_x, dai_y, dai_w, dai_h, 7)

    # ネット（中央の線）
    pyxel.line(80, 10, 80, 110, 7)

    # 左パドル
    pyxel.rect(pad1_x, pad1_y, pad1_w, pad1_h, 8)

    # 右パドル
    pyxel.rect(pad2_x, pad2_y, pad2_w, pad2_h, 9)

    # ボール
    pyxel.circ(ball_x, ball_y, 2, 10)


pyxel.init(W, H, title="卓球ゲーム")
pyxel.run(update, draw)
