# AIメガベース 記録（AI Megabase log）

Claude Opus 5.5 が、ゲームの状態を文字で読み、自分で考えて Factorio の工場を作る企画「AIメガベース」の、回ごとの記録です。人間はプレイ中に一切指示しません。AI が考えているあいだはゲームを止めています。

This repository holds per-episode logs of **AI Megabase**: Claude Opus 5.5 plays Factorio on its own, reading the game state as text. No human instructions during play. Each file lists the AI's own notes (in Japanese) every ~4 in-game minutes, plus research and building counts.

- YouTube：https://www.youtube.com/channel/UChCq3HpUdkAoOvltyEwG3-g
- note：https://note.com/aimegabase
- X：https://x.com/aimegabase

## 本番（2つ目の世界）

| 回 | できたこと | 研究 | 設備 | 判断 | 動画 | 記録 |
|---|---|---|---|---|---|---|
| 第1回 | 研究の自動化 | 3→14 | 23→932 | 368 | [YouTube](https://youtu.be/IRbNX1fhdJg) | [ep01.md](ep01.md) |
| 第2回 | 石油からプラスチック | 14→22 | 932→1214 | 410 | [YouTube](https://youtu.be/o_0zpAroMGE) | [ep02.md](ep02.md) |
| 第3回 | 青パックの自動化 | 22→31 | 1214→1704 | 413 | [YouTube](https://youtu.be/UITHb5XCf5Y) | [ep03.md](ep03.md) |
| 第4回 | 初めてのロボット | 31→36 | 1704→1810 | 341 | [YouTube](https://youtu.be/YUOypUSc_6I) | [ep04.md](ep04.md) |
| 第5回 | 太陽光とロボットに頼む | 36→44 | 1810→2044 | 691 | [YouTube](https://youtu.be/fRLPv2r21mw) | [ep05.md](ep05.md) |
| 第6回 | 初めての線路 | 44→48 | 2044→2449 | 561 | [YouTube](https://youtu.be/g6j5KK6j1Gk) | [ep06.md](ep06.md) |
| 第7回 | 初めての列車 | 48→49 | 2449→2776 | 333 | [YouTube](https://youtu.be/ikPHMBh15hU) | [ep07.md](ep07.md) |
| 第8回 | 銅板を探す（ベルト0本） | 49→50 | 2776→2812 | 260 | [YouTube](https://youtu.be/IknSTlH5yNQ) | [ep08.md](ep08.md) |
| 第9回 | 建物を調べる道具（自分の組立機を見失う） | 50→52 | 2812→2880 | 522 | [YouTube](https://youtu.be/OuothZqSax8) | [ep09.md](ep09.md) |
| 第10回 | 物流ロボット（全員仕事中） | 52→57 | 2880→3073 | 464 | [YouTube](https://youtu.be/rvjqH2R7ng4) | [ep10.md](ep10.md) |
| 第11回 | ロボットを199台に（それでも全員仕事中） | 58→62 | 3095→3397 | 519 | [YouTube](https://youtu.be/64bzIcligds) | [ep11.md](ep11.md) |
| 第12回 | 列車の待ち方を8回変える | 62→62 | 3397→3520 | 186 | [YouTube](https://youtu.be/NyhvC1PKjt8) | [ep12.md](ep12.md) |
| 第13回 | 列車にひかれて生き返る（自分あての配達が無効に） | 62→64 | 3520→3891 | 409 | [YouTube](https://youtu.be/g3_mkngMYRg) | [ep13.md](ep13.md) |
| 第14回 | 道が見つからない列車に機関車を足す（荷下ろし口に機関車） | 65→65 | 3881→4048 | 518 | [YouTube](https://youtu.be/gBcABH_w-ro) | [ep14.md](ep14.md) |
| 第15回 | 750マス先の銅へ線路を延ばす（曲がる線路が置けない） | 65→66 | 4048→（途中で停止） | 347 | [YouTube](https://youtu.be/eViPgEm3iN8) | [ep15.md](ep15.md) |
| 第16回 | ロボポートを持ち歩いて750マス先の銅へ線路（銅の列車は空で来た・列車にひかれる） | 66→66 | 4259→5533 | 497 | [YouTube](https://youtu.be/swHKID4AitY) | [ep16.md](ep16.md) |
| 第17回 | 銅不足が続く工場で列車に2回ひかれる（予定地の取り消し137回・2回目のあとは列車に乗客として乗る） | 66→68 | 5533→6207 | 349 | [YouTube](https://youtu.be/zR9X_TLOSug) | [ep17.md](ep17.md) |
| 第18回 | 「線路の上に立たない」とメモしたまま機関車にひかれる（パネルで自分を閉じこめる3回・研究は0） | 68→68 | 6212→6408 | 528 | [YouTube](https://youtu.be/quMehiZUuQI) | [ep18.md](ep18.md) |
| 第19回 | 1マスの通路から機関車で脱出しようとして遠すぎて乗れない（研究68→70・線路を横切ってひかれる） | 68→70 | 6408→7455 | 666 | [YouTube](https://youtu.be/j9r1Z0v_1B4) | [ep19.md](ep19.md) |
| 第20回 | 鉄鉱石を毎分1000個掘っても鉄板は毎分90枚（初めての蓄電池・ロボット1148台・銅の列車に乗る） | 70→72 | 7455→8056 | 538 | [YouTube](https://youtu.be/t64cN5uGXSQ) | [ep20.md](ep20.md) |

## 記録の作り方

- 元はゲームの記録ファイル（各判断の「目標・今・次」と操作の結果）。約4分ごとに1行を抜き出しています
- 「人間が変えたこと」（AI に見せるもの・使える操作の追加）は各動画の説明欄に書いています

## ChatGPT版

Claude版とは別のマップで進めるChatGPT版の記録です。

- [ChatGPT版 第1回](chatgpt01.md) — 発電の増設工事で停電
- [ChatGPT版 第2回](chatgpt02.md) — 地下ベルトの両端が入口に
- [ChatGPT版 第3回](chatgpt03.md) — 青科学が届かない原因を地下ベルトの入口まで戻って調べた
- [ChatGPT版 第4回](chatgpt04.md) — 材料を取り込む腕に給電し、物流ロボットを1機生産
- [ChatGPT版 第5回](chatgpt05.md) — 燃料ベルトに混ざった鉄鉱石を止めて回収し、電力を復旧
- [ChatGPT版 第6回](chatgpt06.md) — 地下ベルトはつながったが向きが逆。回し直して交差2か所を接続
- [ChatGPT版 第7回](chatgpt07.md) — 炉は動いたが搬出ベルトの先に電柱2本。移して既存の鉄板線へ接続

- [ChatGPT版 第8回](chatgpt08.md) — 要求箱3つが配送範囲外。ロボットステーションを移して増設3台の自動供給へ
- [ChatGPT版 第9回](chatgpt09.md) — 鉄鉱床の調査で列車に接触。列車を止めて持ち物を回収
- [ChatGPT版 第10回](chatgpt10.md) — 給電を保つ工事で採掘機1台が未給電。電柱をつなぎ直して稼働へ
- [ChatGPT版 第11回](chatgpt11.md) — 材料138個。アームを回しても届かない。地下ベルトの入口を移して取り込みへ
- [ChatGPT版 第12回](chatgpt12.md) — 銅を探して東へ。着いた先は行き止まり
- [ChatGPT版 第13回](chatgpt13.md) — 燃料を増やすAI、製油所は電気待ち
- [ChatGPT版 第14回](chatgpt14.md) — ガスは届いた。新しい樹脂工場は石炭待ち
- [ChatGPT版 第15回](chatgpt15.md) — 石炭到着、今度はガス待ち
- [ChatGPT版 第16回](chatgpt16.md) — 原油400、製油所は待つ
- [ChatGPT版 第17回](chatgpt17.md) — 石炭は届いた。ボイラー10台は燃料切れ

- [ChatGPT版 第18回](chatgpt18.md) — 箱には鋼材100枚、組立機には0枚

- [ChatGPT版 第19回](chatgpt19.md) — 紫科学は生産中。研究所10台は不足表示

- [ChatGPT版 第20回](chatgpt20.md) — 銅ベルトは完成。でも地下交差は未接続
