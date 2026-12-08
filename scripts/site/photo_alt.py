# -*- coding: utf-8 -*-
"""各棟ページの写真の説明(alt)。2026-12-09、写真を1枚ずつ見て、写っているものだけを書いた。
並びは content_ja.py の ROOMS[...]['photos'] と同じ。写真を入れ替えたら、ここも同じ順に直すこと。
お風呂は温泉ではないので「温泉」と書かない。木の浴槽は檜(増元さん確認 2026-12-09)。それ以外で写真から断定できないことは書かない。
各行: (ja, en, zh-cn, ko)。zh-tw は zh-cn から自動変換。"""
from opencc import OpenCC
_S2T = OpenCC('s2tw')

ALT = {
'geihinkan': [
 ('森に面した浴槽', 'Bath facing the forest', '面向森林的浴池', '숲을 향한 욕조'),
 ('外観', 'Exterior', '外观', '외관'),
 ('屏風絵のある和室', 'Japanese-style room with folding-screen paintings', '有屏风画的和室', '병풍 그림이 있는 일본식 방'),
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
 ('ベッド2台の寝室', 'Bedroom with two beds', '设有两张床的卧室', '침대 2대가 있는 침실'),
 ('本棚と椅子のある窓辺', 'Window corner with a bookshelf and chair', '有书架和椅子的窗边', '책장과 의자가 있는 창가'),
 ('檜の浴槽のある浴室', 'Bathroom with a hinoki cypress tub', '设有桧木浴缸的浴室', '히노키 욕조가 있는 욕실'),
 ('森に面した浴槽とデッキ', 'Bath and deck facing the forest', '面向森林的浴池与露台', '숲을 향한 욕조와 데크'),
],
'korokan': [
 ('檜の浴槽のある浴室', 'Bathroom with a hinoki cypress tub', '设有桧木浴缸的浴室', '히노키 욕조가 있는 욕실'),
 ('門と玄関', 'Gate and entrance', '大门与玄关', '대문과 현관'),
 ('畳敷きの寝室', 'Bedroom with tatami flooring', '铺榻榻米的卧室', '다다미가 깔린 침실'),
 ('円卓と赤い椅子の食卓', 'Dining table with a round table and red chairs', '圆桌与红色椅子的餐桌', '원탁과 빨간 의자가 있는 식탁'),
 ('檜の浴槽', 'Hinoki cypress bathtub', '桧木浴缸', '히노키 욕조'),
 ('ベッド2台の寝室', 'Bedroom with two beds', '设有两张床的卧室', '침대 2대가 있는 침실'),
 ('ベッドと食卓のある部屋', 'Room with beds and a dining table', '设有床和餐桌的房间', '침대와 식탁이 있는 방'),
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
 ('絵が掛かる畳の部屋', 'Tatami room with framed pictures', '挂有画作的榻榻米房间', '그림이 걸린 다다미방'),
 ('ソファのある部屋', 'Room with a sofa', '设有沙发的房间', '소파가 있는 방'),
 ('浴室の浴槽', 'Bathtub in the bathroom', '浴室的浴缸', '욕실의 욕조'),
],
'seiseisya': [
 ('丸窓のある和室', 'Japanese-style room with a round window', '有圆窗的和室', '둥근 창이 있는 일본식 방'),
 ('庭と外観', 'Garden and exterior', '庭园与外观', '정원과 외관'),
 ('檜の浴槽のある浴室', 'Bathroom with a hinoki cypress tub', '设有桧木浴缸的浴室', '히노키 욕조가 있는 욕실'),
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
 ('丸窓と障子のある和室', 'Japanese-style room with a round window and shoji screens', '有圆窗和障子的和室', '둥근 창과 장지문이 있는 일본식 방'),
 ('庭に面したカウンター席', 'Counter seats facing the garden', '面向庭园的吧台座位', '정원을 향한 카운터석'),
 ('玄関', 'Entrance', '玄关', '현관'),
 ('丸窓のある和室', 'Japanese-style room with a round window', '有圆窗的和室', '둥근 창이 있는 일본식 방'),
],
'bunshinkan': [
 ('ガラス戸に囲まれた円卓の部屋', 'Room with a round table surrounded by glass doors', '被玻璃门环绕的圆桌房间', '유리문으로 둘러싸인 원탁의 방'),
 ('外観', 'Exterior', '外观', '외관'),
 ('軒下のウッドデッキ', 'Wooden deck under the eaves', '屋檐下的木质露台', '처마 아래 우드 데크'),
 ('ソファのある居間', 'Living room with a sofa', '设有沙发的起居室', '소파가 있는 거실'),
 ('浴室へ続く廊下', 'Corridor leading to the bathroom', '通往浴室的走廊', '욕실로 이어지는 복도'),
 ('ウッドデッキと庭', 'Wooden deck and garden', '木质露台与庭园', '우드 데크와 정원'),
 ('浴室', 'Bathroom', '浴室', '욕실'),
 ('円卓とソファのある居間', 'Living room with a round table and sofa', '设有圆桌和沙发的起居室', '원탁과 소파가 있는 거실'),
],
'edokan': [
 ('火の入ったかまど', 'Kamado stove with a fire lit', '生着火的灶台', '불을 지핀 아궁이'),
 ('かまどと自在鉤のある土間', 'Earthen-floor room with a kamado stove and hearth hook', '有灶台和自在钩的土间', '아궁이와 화로 걸이가 있는 흙바닥 공간'),
 ('丸い浴槽のある浴室', 'Bathroom with a round tub', '设有圆形浴缸的浴室', '둥근 욕조가 있는 욕실'),
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
 ('檜の浴槽のある浴室', 'Bathroom with a hinoki cypress tub', '设有桧木浴缸的浴室', '히노키 욕조가 있는 욕실'),
 ('座卓のある和室', 'Japanese-style room with a low table', '设有矮桌的和室', '좌탁이 있는 일본식 방'),
 ('囲炉裏のある部屋', 'Room with an irori hearth', '设有地炉的房间', '이로리(화로)가 있는 방'),
 ('タイル張りの流し台', 'Tiled sink', '铺瓷砖的水槽', '타일로 된 개수대'),
 ('かまどのある土間', 'Earthen-floor room with a kamado stove', '有灶台的土间', '아궁이가 있는 흙바닥 공간'),
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
],
'hinokinoma': [
 ('ベッドのある寝室', 'Bedroom with a bed', '设有床的卧室', '침대가 있는 침실'),
 ('外観', 'Exterior', '外观', '외관'),
 ('檜の浴槽のある浴室', 'Bathroom with a hinoki cypress tub', '设有桧木浴缸的浴室', '히노키 욕조가 있는 욕실'),
 ('ソファと座卓', 'Sofa and low table', '沙发与矮桌', '소파와 좌탁'),
 ('格天井の広間とベッド', 'Main room with a coffered ceiling and beds', '格子天花板的大厅与床', '격자 천장의 넓은 방과 침대'),
 ('格天井の広間（ソファとベッド）', 'Main room with a coffered ceiling (sofa and beds)', '格子天花板的大厅（沙发与床）', '격자 천장의 넓은 방(소파와 침대)'),
 ('玄関', 'Entrance', '玄关', '현관'),
 ('窓辺のベッド', 'Bed by the window', '窗边的床', '창가의 침대'),
],
}
_I = {'ja': 0, 'en': 1, 'zh-cn': 2, 'zh-tw': 2, 'ko': 3}
_SEP = {'ja': '：', 'en': ': ', 'zh-cn': '：', 'zh-tw': '：', 'ko': ': '}


def alts(room_key, room_name, lang, n):
    """その棟の写真 n 枚ぶんの alt。数が合わないときは、番号だけの安全な書き方に戻す。"""
    rows = ALT.get(room_key) or []
    if len(rows) != n:
        return None
    out = []
    for r in rows:
        t = r[_I[lang]]
        if lang == 'zh-tw':
            t = _S2T.convert(t)
        out.append(room_name + _SEP[lang] + t)
    return out
