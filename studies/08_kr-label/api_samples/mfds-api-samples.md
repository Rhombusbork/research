# 식약처 API가 준 데이터, 그대로

출처: 식품의약품안전처 「의약품 제품 허가정보」 API의 허가 상세정보, 2027-01-02에 받음. 내용과 태그는 고치지 않았다. 긴 글이 든 칸만 「아래 원문」이라고 적고 바로 밑에 펼쳐 놓았다. `null`은 빈칸이다.

| 약 | 제품명 | 구분 | 주의사항 길이 | 마지막 변경일 |
|---|---|---|---|---|
| 타이레놀 | 타이레놀정500밀리그람(아세트아미노펜) | 일반의약품 | 8,620자 | 20260408 |
| 노바스크 | 노바스크정5밀리그람(암로디핀베실산염) | 전문의약품 | 14,124자 | 20240830 |
| 아스피린프로텍트 | 아스피린프로텍트정100밀리그람 | 일반의약품 | 13,952자 | 20260306 |
| 쿠파린(와파린) | 쿠파린정2밀리그램(와파린나트륨) | 전문의약품 | 14,965자 | 20221124 |
| 리리카 | 리리카캡슐75밀리그램(프레가발린) | 전문의약품 | 22,305자 | 20261215 |
| 글루코파지 | 글루코파지정500밀리그램(메트포르민염산염) | 전문의약품 | 22,167자 | 20261002 |
| 리피토 | 리피토정10밀리그램(아토르바스타틴칼슘삼수화물) | 전문의약품 | 56,881자 | 20260303 |

## 타이레놀

```json
{
  "ITEM_SEQ": "202106092",
  "ITEM_NAME": "타이레놀정500밀리그람(아세트아미노펜)",
  "ENTP_NAME": "켄뷰코리아판매유한회사",
  "ITEM_PERMIT_DATE": "20210823",
  "CNSGN_MANUF": null,
  "ETC_OTC_CODE": "일반의약품",
  "CHART": "흰색의 장방형 필름코팅정제",
  "BAR_CODE": "8806469025705,8806469025712,8806469025729,8806469025736,8806723002305,8806723002312,8806723002329,8806723002336,8806723002343",
  "MATERIAL_NAME": "총량 : 1정615.04밀리그램|성분명 : 아세트아미노펜|분량 : 500|단위 : 밀리그램|규격 : USP|성분정보 :",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/202106092/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/202106092/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/202106092/NB",
  "INSERT_FILE": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/202106092/II",
  "STORAGE_METHOD": "밀폐용기, 실온보관(1-30℃)",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "블리스터  - 10정/상자[10정/PTP*1],블리스터  - 8정/상자[8정/PTP*1],병 - 30정/병,병 - 110정/병",
  "EDI_CODE": null,
  "PERMIT_KIND_NAME": "신고",
  "ENTP_NO": "85",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품 및 의약외품 수입업",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20260408",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상의 주의사항, 2026-04-08/사용상주의사항변경(부작용포함), 2025-11-10/사용상의 주의사항, 2022-12-06/제품명, 2021-12-13",
  "TOTAL_CONTENT": "1615.04",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M040353]아세트아미노펜",
  "INGR_NAME": "[M040450]옥수수전분|[M040567]카르나우바납|[M080615]분말셀룰로오스|[M085786]전분글리콜산나트륨|[M086809]전호화전분|[M110697]오파드라이흰색(YS-1-7027)|[M223556]스테아르산마그네슘",
  "ATC_CODE": "N02BE01",
  "ITEM_ENG_NAME": "Tylenol Tablet 500mg",
  "ENTP_ENG_NAME": "Kenvue Korea Selling & Distribution LLC",
  "MAIN_INGR_ENG": "Acetaminophen",
  "BIZRNO": "1068649891",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 타이레놀 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="1. 주효능·효과">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[감기로 인한 발열 및 동통(통증), 두통, 신경통, 근육통, 월경통, 염좌통(삔 통증)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 질환에도 사용할 수 있다.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[치통, 관절통, 류마티양 동통(통증)]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 타이레놀 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[만 12세 이상 소아 및 성인:]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1회 1~2정씩 1일 3-4회 (4-6시간 마다) 필요시 복용한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1일 최대 4그램 (8정)을 초과하여 복용하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 가능한 최단기간동안 최소 유효용량으로 복용한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 타이레놀 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 경고">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 매일 세잔 이상 정기적으로 술을 마시는 사람이 이 약이나 다른 해열 진통제를 복용해야 할 경우 반드시 의사 또는 약사와 상의해야 한다. 이러한 사람이 이 약을 복용하면 간손상이 유발될 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 아세트아미노펜을 복용한 환자에서 매우 드물게 급성 전신성 발진성 농포증(급성 전신성 발진성 고름물집증)(AGEP), 스티븐스 - 존슨 증후군(SJS), 독성 표피 괴사용해(TEN), 호산구 증가 및 전신 증상 동반 약물 반응(DRESS)과&nbsp;같은 중대한 피부 반응이 보고되었고, 이러한 중대한 피부반응은 치명적일 수 있다. 따라서 이러한 중대한 피부반응의 징후에 대하여 환자들에게 충분히 알리고, 이 약 투여 후 피부발진이나 다른 과민반응의 징후가 나타나면 즉시 복용을 중단하도록 하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 이 약은 아세트아미노펜을 함유하고 있다. 아세트아미노펜으로 일일 최대 용량(4,000mg)을 초과할 경우 간손상을 일으킬 수 있으므로 이 약을 일일 최대 용량(4000mg)을 초과하여 복용하여서는 아니되며, 아세트아미노펜을 포함하는 다른 제품과 함께 복용하여서는 안 된다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음과 같은 사람은 이 약을 복용하지 말 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약에 과민증 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 소화성궤양 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 심한 혈액 이상 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 심한 간장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 심한 신장(콩팥)장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 심한 심장기능저하 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 아스피린 천식(비스테로이드성 소염(항염)제에 의한 천식발작 유발) 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 다음의 약물을 복용한 환자 : 바르비탈계 약물, 삼환계 항우울제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 알코올을 복용한 사람]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 다음과 같은 사람은 이 약을 복용하기 전에 의사, 치과의사, 약사와 상의할 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 간장애 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 신장(콩팥)장애 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 소화성궤양의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 혈액이상 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 출혈경향이 있는 환자(혈소판기능이상이 나타날 수 있다.)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 심장기능이상이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 과민증의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 기관지 천식 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 고령자(노인)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 임부 또는 수유부]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 다음의 약물을 복용하는 환자 : 와파린, 플루클록사실린]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 글루타치온 보유량이 낮은 상태 환자]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 다음과 같을 경우 이 약의 복용을 즉각 중지하고 의사, 치과의사, 약사와 상의할 것. 상담시 가능한 한 이 첨부문서를 소지할 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 쇽: 쇽, 아나필락시양 증상 (과민성유사증상 : 호흡곤란, 온몸이 붉어짐, 혈관부기, 두드러기 등), 천식발작]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 혈액: 혈소판 감소, 과립구감소, 용혈성(적혈구 파괴성)빈혈, 메트헤모글로빈혈증, 혈소판기능 저하(출혈시간 연장), 청색증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 과민증: 과민증상(얼굴부기, 호흡곤란, 땀이 남, 저혈압, 쇽)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 소화기: 구역, 구토, 식욕부진, 장기복용시 위장출혈, 소화성궤양, 천공(뚫림) 등의 위장관계 이상반응]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 피부: 발진, 알레르기 반응, 피부점막안 증후군(스티븐스-존슨 증후군), 중독성표피괴사용해(리엘 증후군)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 대사 및 영양장애: 고음이온차 대사성 산증(HAGMA)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 기타: 장기투여시 만성간괴사, 급성췌장(이자)염, 만성간염, 신장(콩팥)독성]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 과량투여: 간장, 신장(콩팥), 심근의 괴사]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 이 약에 대해 시판 후 조사에서 보고된 추가적 이상반응은 아래 표와 같다. 발현빈도는 매우 흔히 ≥1/10, 흔히 ≥1/100 및 &lt;1/10, 흔하지 않게 ≥1/1,000 및 &lt;1/100, 드물게 ≥1/10,000 및 &lt;1/1,000, 매우 드물게 &lt;1/10,000 이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<tbody> 
 <tr> 
  <td> <p>면역계 장애</p> <p>매우 드물게 : 아나필락시스 반응, 과민증</p> <p>피부 및 피하(피부밑)조직 장애</p> <p>매우 드물게 : 두드러기, 소양성(가려움) 발진, 발진, 고정발진</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[표. 자발적 보고율로부터 추정한 빈도에 따른 이 약의 시판후 경험에서 밝혀진 이상반응]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 국내 부작용 보고자료의 분석·평가에 따라 다음의 이상반응을 추가한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[● 간담도계: AST 상승, ALT 상승]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[● 피부: 고정발진]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 기타 이 약을 복용시 주의할 사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 일반적주의]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(1) 과민증상을 예측하기 위해 충분한 상담을 받아야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(2) 소염(항염)진통제에 의한 치료는 원인요법이 아닌 대증요법(증상별로 치료하는 방법)이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(3) 만성질환에 사용하는 경우에는 다음 사항을 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[가. 장기복용하는 경우 정기적인 임상검사(요검사, 혈액검사, 간기능검사 등)를 받고 이상이 있을 경우 감량(줄임), 복용중지 등의 적절한 조치를 해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[나. 약물요법 이외의 치료법도 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(4) 급성질환에 사용하는 경우에는 다음 사항을 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[가. 급성통증 및 발열의 정도를 고려하여 복용한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[나. 원칙적으로 동일한 약물의 장기복용은 피한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[다. 원인요법이 있는 경우에는 실시한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(5) 소아 및 고령자(노인)는 최소 필요량을 복용하고 이상반응에 유의한다. 과도한 체온강하, 허탈, 사지냉각 등이 나타날 수 있으므로, 특히 고열을 수반하는 소아 및 고령자(노인) 또는 소모성 질환 환자의 경우 복용 후의 상태를 충분히 살펴야한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(6) 다른 소염(항염)진통제와 함께 복용하는 것은 피한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(7) 의사 또는 약사의 지시없이 통증에 10일 이상(성인) 또는 5일 이상(소아) 복용하지 않고 발열에 3일 이상 복용하지 않는다. 통증이나 발열 증상이 지속되거나 악화될 경우, 또는 새로운 증상이 나타날 경우 의사 또는 약사와 상의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(8) 고혈압 환자의 경우 의사 또는 약사의 지시가 없는 한 상기 명시된 기간보다 더 길게 이 약을 복용하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(9) 이 약 복용 시 감염증을 겉으로 나타나지 않게 할 수 있으므로 감염증이 합병된 환자의 경우에 의사처방에 따라 적절한 항균제를 함께 복용해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(10) 아세트아미노펜과 플루클록사실린의 병용투여에서 피로글루타민 산증으로 인한 고음이온차 대사성 산증(High anion gap metabolic acidosis, HAGMA)이 보고되었다. 가장 위험도가 높은 환자는 패혈증, 중증의 신기능 장애, 영양실조 등 기저질환이 있는 환자이며, 이 환자들은 한 가지 또는 두 가지 약물을 모두 중단한 후에 호전되었다. 이 약과 플루클록사실린을 동시에 복용할 경우 주의를 기울여야 하고 HAGMA가 의심되면 이 약 및/또는 플루클록사실린 투여를 중단한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 과량투여시의 처치]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약을 과량복용시 어떠한 명백한 증상이나 징후가 없더라도 신속하게 의학적 처치를 받아야 한다. 10~12시간 이내에 N-아세틸시스테인 정맥주사를 투여받거나 메치오닌을 경구복용하여 간을 보호해야한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 저장상의 주의사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 밀폐용기, 실온(1~30℃)보관]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 어린이의 손이 닿지 않는 곳에 보관한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 의약품을 원래의 용기에서 꺼내어 다른 용기에 보관하는 것은 의약품의 오용(잘못 사용)에 따른 사고 발생이나 의약품 품질 저하의 원인이 될 수 있으므로 원래의 용기에 넣고 꼭 닫아 보관한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 노바스크

```json
{
  "ITEM_SEQ": "200610660",
  "ITEM_NAME": "노바스크정5밀리그람(암로디핀베실산염)",
  "ENTP_NAME": "비아트리스코리아(주)",
  "ITEM_PERMIT_DATE": "20060906",
  "CNSGN_MANUF": null,
  "ETC_OTC_CODE": "전문의약품",
  "CHART": "흰색의 팔각형 정제",
  "BAR_CODE": "8800734003603,8800734003610,8800734003627,8806489000300,8806489000317,8806489000324,8806489000331",
  "MATERIAL_NAME": "총량 : 1정 (200 밀리그램) 중|성분명 : 암로디핀베실산염|분량 : 6.944|단위 : 밀리그램|규격 : EP|성분정보 : 암로디핀으로서 5 mg",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200610660/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200610660/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200610660/NB",
  "INSERT_FILE": "",
  "STORAGE_METHOD": "기밀용기, 실온(1-30℃)보관",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "30정(10정/블리스터X3), 500정/병",
  "EDI_CODE": "073400360",
  "PERMIT_KIND_NAME": "신고",
  "ENTP_NO": "933",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품 및 의약외품 수입업",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20240830",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상주의사항변경(부작용포함), 2024-08-30/사용상의 주의사항, 2024-01-31/사용상주의사항변경(부작용포함), 2020-08-04/용법용량변경, 2019-09-05/사용상주의사항변경(부작용포함), 2019-06-12/용법용량변경, 2019-06-12/사용상주의사항변경(부작용포함), 2018-10-15/사용상주의사항변경(부작용포함), 2017-10-27/사용상주의사항변경(부작용포함), 2017-10-25/사용상주의사항변경(부작용포함), 2017-05-17/사용상주의사항변경(부작용포함), 2014-12-11/사용상주의사항변경(부작용포함), 2013-10-11/사용상주의사항변경(부작용포함), 2012-05-18/사용상주의사항변경(부작용포함), 2010-02-02/효능효과변경, 2007-09-06",
  "TOTAL_CONTENT": "1정 (200 밀리그램) 중",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M222875]암로디핀베실산염",
  "INGR_NAME": "[M060073]미결정셀룰로오스|[M071119]전분글리콜산나트륨|[M091374]무수인산수소칼슘|[M223556]스테아르산마그네슘",
  "ATC_CODE": "C08CA01",
  "ITEM_ENG_NAME": "Norvasc Tab. 5mg",
  "ENTP_ENG_NAME": "Viatris",
  "MAIN_INGR_ENG": "Amlodipine Besylate",
  "BIZRNO": "3158601434",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 노바스크 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="1. 고혈압, 관상동맥의 고정폐쇄(안정형협심증) 또는 관상혈관계의 혈관경련과 혈관수축(이형협심증)에 의한 심근성허혈증" />
    <ARTICLE title="2. 최근 혈관조영술로 관상동맥심질환이 확인된 환자로 심부전이 없거나 심박출량이 40% 미만이 아닌 환자의">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[-협심증으로 인한 입원의 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[-관상동맥 혈관재생술에 대한 위험성 감소]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 노바스크 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[&lt;성인&gt;]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[암로디핀으로서 1일 1회 5mg을 경구투여하며 환자의 반응에 따라 1일 최고 10 mg까지 증량할 수 있다. 연령, 증상에 따라 적절히 증감한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[&lt;소아 (만 6-17세)&gt;]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[효과적인 혈압강하를 위한 암로디핀의 경구투여 용량은 1일 1회 2.5 mg-5 mg이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소아환자에서 1일 5 mg을 초과하는 용량은 연구되지 않았다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 노바스크 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 다음 환자에게는 투여하지 말 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약 또는 다른 디히드로피리딘계 약물 (암로디핀은 디히드로피리딘계 칼슘채널차단제이다)에 과민증의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 수유부]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 중증의 간기능장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 중증의 대동맥판협착증 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 쇽 환자]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에는 신중히 투여할 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 중증의 저혈압 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 투석을 해야 하는 신부전 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 고령자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 임부 또는 임신하고 있을 가능성이 있는 여성 ( '6. 임부 및 수유부에 대한 투여항' 참조)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 암로디핀은 내약성이 좋다. 고혈압 및 협심증환자에 대한 위약대조 임상시험에서, 가장 흔하게 나타난 이상반응은 다음과 같다:]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[혈관계: 홍조]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[전신: 피로, 부종]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심혈관계: 심계항진]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[중추 및 말초신경계: 현기증, 두통, 졸음]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소화기계: 복통, 오심]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임상시험에서 이 약과 연관되어 임상적으로 유의한 실험실적검사 이상은 관찰되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 시판 후 비교적 적은 빈도로 관찰된 이상반응은 다음과 같다:]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[전신: 무력, 권태감, 통증, 체중의 증가/감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[혈관계: 저혈압, 혈관염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[신경계: 긴장항진, 감각저하/감각이상, 말초신경병증, 실신, 미각이상, 진전, 추체외로 장애]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[생식기계: 발기기능장애, 여성형 유방]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소화기계: 배변습관의 변화, 구강건조, 소화불량(위염), 치은 비후, 췌장염, 구토]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[대사/영양: 고혈당]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[근골격계: 관절통, 요통, 근육경련, 근육통]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[혈액 및 림프계: 백혈구감소증, 혈소판감소증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[정신계: 불면, 기분변화]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[호흡기계: 기침, 호흡곤란, 비염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[피부/부속기계: 탈모, 다한증, 자반병, 피부 변색, 두드러기, 독성표피괴사용해]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[감각기계: 귀에서 소리가 남, 시각이상]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[비뇨기계: 배뇨빈도 증가, 배뇨장애, 야뇨증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[간담도계: 간염, 황달, 간효소치의 상승 등이 매우 드물게 보고되었으며, 이들의 대부분은 담즙울체성과 관련이 있었다. 입원이 필요할 만큼 중증이었던 일부 경우에서는 암로디핀의 사용과 연관이 있다고 보고되었으나, 대부분 많은 경우에서는 암로디핀과의 인과관계가 불명확하다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[드물게 소양증, 발진, 혈관부종, 다형성홍반을 포함한 알레르기반응이 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 다른 칼슘채널 저해제에서와 마찬가지로, 다음의 이상반응들이 드물게 보고되었는데 이들이 기저질환으로 인한 것인지 약물에 의한 것인지는 구별을 할 수 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심근경색, 부정맥(서맥, 심실성빈맥, 심방성세동 포함), 흉통]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 기타 다음과 같은 이상반응이 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심혈관계: 때때로 혈압강하, 동방블록 또는 방실블록, 드물게 복부불쾌감 등이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소화기계: 때때로 심와부통, 설사, 묽은 변, 변비 등이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[피부: 드물게 피부홍통증, 반점상 구진성 발진 등이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[기타: 때때로 두중, 열감, 내당력저하, 쇠약등이 나타날 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 심부전환자에 대한 투여: 허혈성 병인이 없는 뉴욕심장학회(NYHA) III, IV등급의 심부전환자에 대한 암로디핀의 장기간, 위약대조시험 (PRAISE-2) 에서 암로디핀은 위약과 비교 시 심부전의 악화율에 유의적인 차이가 없음에도 불구하고 폐부종 보고의 증가와 연관이 있었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 간기능 손상환자에 대한 투여: 모든 칼슘 antagonist와 마찬가지로 암로디핀의 반감기는 간기능부전환자에서 길어졌으며, 이들 환자에 대한 권장용량은 확립되지 않았다. 그러므로, 이런 환자들은 주의하여 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 혈장농도 반감기가 길어 투여를 중지한 후에도 완만한 혈압강하작용이 나타나므로, 투여 중지 후 다른 혈압강하제를 투여하는 경우에는 용량 및 투여간격에 주의하고 환자의 상태를 관찰하면서 신중히 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 효과발현이 천천히 나타나므로 응급 치료를 요하는 불안정형협심증에는 효과를 기대할 수 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 운전 및 기계사용에 대한 영향]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[암로디핀의 임상적 사용경험에 근거하여 볼 때 암로디핀은 운전 또는 기계사용능력을 저하시키지는 않는 것으로 보인다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 암로디핀은 티아지드계 이뇨제, 알파차단제, 베타차단제, ACE저해제, 작용시간이 긴 질산염제제, 니트로글리세린 설하정, 비스테로이드성 소염제, 항생제, 경구 혈당강하제와 병용 시 안전하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 사람혈장을 이용한 실험실적자료는 암로디핀이 디곡신, 페니토인, 와파린, 인도메타신의 단백결합에 영향을 미치지 않는 다는 것을 알려준다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 자몽쥬스: 20명의 건강한 지원자에서 240 mL의 자몽쥬스와 암로디핀 10 mg의 단회병용투여는 암로디핀의 약동학에 유의한 영향을 미치지 않았다. 이 시험에서 암로디핀의 주 대사경로인 CYP3A4에서의 유전적 다형성 (genetic polymorphism) 에 대한 영향평가는 이루어지지 않았다. 따라서, 암로디핀은 자몽이나 자몽쥬스와 병용시 일부 환자에서 생체이용률 증가로 인한 혈압강하 효과의 증가가 나타날 수 있으므로, 병용투여를 권장하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 단트롤렌 (주입): IV를 통해 베라파밀, 단트롤렌을 투여하는 동물실험에서 치명적인 심실연축이 지속적으로 관찰되었다. 암로디핀과 단트롤렌의 동시투여는 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 바클로펜: 혈압강하 효과를 증가시키므로, 필요한 경우 혈압과 용량을 주의하여 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 클래리트로마이신: 클래리트로마이신은 시토크롬 P3A4 저해제이다. 클래리트로마이신을 이 약과 병용투여시 저혈압의 위험이 증가하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약과 클래리트로마이신을 병용투여시 환자를 주의깊게 관찰하는 것이 권장된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 다른 약물들이 암로디핀에 미치는 영향]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 시메티딘: 암로디핀과의 병용투여 시 암로디핀의 약동학에 영향이 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 알루미늄/마그네슘 (제산제): 알루미늄/마그네슘 제산제와 단회용량의 암로디핀과 병용투여 시 암로디핀의 약동학에 유의적인 영향이 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 실데나필: 원발성 고혈압환자에 실데나필 100 mg 단회용량의 투여는 암로디핀의 약동학적 파라메타에 영향을 미치지 않았다. 암로디핀과 실데나필을 병용투여 시, 각 약물은 단독적으로 각각의 혈압저하효과를 발휘한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(4) 시토크롬 P3A4 저해제: 고령의 (만 69세-87세) 고혈압환자에서 1일 딜티아젬 180 mg과 암로디핀 5 mg의 병용투여는 암로디핀의 전신노출을 57%까지 증가 시켰다. 건강한 지원자 (만 18-43세)에서 에리트로마이신의 병용투여는 암로디핀의 전신노출을 유의적으로 변화시키지 않았다(AUC의 22% 증가). 비록, 이에 대한 임상적 연관성은 밝혀지지는 않았으나, 고령자에서 약동학적 변화가 더 나타날 수 있다. 강력한 시토크롬 P3A4 저해제 (예, 케토코나졸, 이트라코나졸, 리토나비어)가 암로디핀의 혈장 농도를 딜티아젬과의 병용투여에서 나타난 것보다 더 높은 수치로 증가시킬 가능성은 배제할 수 없다. 암로디핀은 시토크롬 P3A4 저해제와 병용투여시 주의하여 투여한다. 그러나, 이런 약물상호 작용으로부터 기인된 이상반응은 보고된 바 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(5) CYP3A4 유도제: CYP3A4 유도제 (예, 리팜피신, 세인트 존스 워트 (hypericum perforatum))와의 병용투여는 암로디핀의 혈장농도를 변화시킬 수 있다. 그러므로 특히 강력한 CYP3A4 유도제와 병용투여하는 기간 및 그 이후에 혈압을 모니터링하고 용량 조절을 고려해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 암로디핀이 다른 약물들에 미치는 영향]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 아토르바스타틴: 아토르바스타틴 80 mg과 암로디핀 10 mg 다회용량을 병용투여시 아토르바스타틴의 항정 약동학적 파라메터에 유의적인 변화가 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 디곡신: 건강한 지원자에게 암로디핀과 디곡신을 병용투여 시 혈청디곡신의 수치 혹은 디곡신의 신장 클리어런스에 변화가 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 에탄올 (알코올): 10 mg 암로디핀의 단회 및 반복투여시 에탄올의 약동학에 유의적인 변화가 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(4) 와파린: 암로디핀과 와파린의 병용투여 시 와파린-프로트롬빈 반응시간에 영향이 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(5) 시클로스포린: 신장이식 환자를 대상으로 시클로스포린과 이 약을 병용투여한 여러 연구에서, 이 약과 병용투여시 시클로스포린의 최저혈중농도는 변화가 없거나 40%까지 증가하는 것으로 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(6) 타크로리무스: 이 약과 병용투여 시 타크로리무스의 혈중농도 증가 위험이 있으므로 타크로리무스로 치료 받는 환자에게 이 약 투여 시 타크로리무스의 혈중농도를 모니터링하고, 타크로리무스의 투여량을 적절히 조절하여 타크로리무스 독성을 피하도록 해야 한다]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(7) mTOR 억제제: mTOR 억제제(예, 시롤리무스, 템시롤리무스, 에베로리무스)는 CYP3A의 기질이다. 암로디핀은 약한 CYP3A 저해제이며, mTOR 억제제와 병용투여시&nbsp;암로디핀이 mTOR 억제제에 대한 노출을 증가시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(8) 심바스타틴: 암로디핀 10 mg과 심바스타틴 80 mg의 다회용량 병용투여는 심바스타틴 단독투여시와 비교하여 심바스타틴의 노출을 77%정도 증가시켰다. 암로디핀을 투여받는 환자에서 심바스타틴 1일 최대 투여용량은 20 mg까지이다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 임부 및 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약의 임부에 대한 안전성은 확립되지 않았다. 인체에 대한 최대 권장 용량의 50배에 해당하는 용량의 암로디핀을 투여한 랫드에서 분만지연 및 연장이 나타난 것외에 동물에 있어서 생식독성은 증명되지 않았으나, 다른 디히드로피리딘계 약물에서는 동물실험에서 기형발생이 보고된 바 있다.&nbsp;따라서, 임부에 대한 투여는 다른 안전한 대체약물이 없는 경우 및 질환 자체가 모체 및 태아에 큰 위험을 줄 경우에만 투여가 권장된다. 이 약을 투여한 랫드에서 수태능에 대한 영향은 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약의 수유부에 대한 안전성은 확립되지 않았다. 따라서, 이 약을 투여하는 동안에는 수유를 중단하는 것이 권장된다. 사람에 대한 투여 경험에서 암로디핀이 사람 모유 중으로 이행된다고 보고된 바 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 소아에 대한 투여" />
    <ARTICLE title="이 약(1일 2.5 mg-5 mg)은 만6세-17세 환자에게 혈압강하 효과가 있다(‘10. 기타 5)소아 임상시험 정보’항&amp;nbsp;참조). 만 6세 미만의 환자에서 혈압에 대한 이 약의 효과는 알려진 바 없다." />
    <ARTICLE title="8. 고령자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[일반적인 용량을 투여하는 것이 권장된다. 암로디핀을 고령자 및 젊은 연령의 환자에게 비슷한 용량으로 투여 시, 내약성이 동일하게 양호하다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 과량투여시의 처치">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심한 과량투여 시 과도한 말초혈관확장과 함께 반사성 빈맥도 나타날 수 있다는 것이 현재까지의 자료에서 언급되었다. 또한, 전신성 저혈압의 증세가 심하고 오랫동안 지속되어 쇽상태에 이르게 되거나 쇽이 일어나는 치명적인 결과가 초래되었다고 보고되었다. 건강한 지원자에게 암로디핀 10 mg을 투여한 즉시 혹은 2시간 후까지 약용탄 (activated charcoal) 을 투여하였을 때 암로디핀의 흡수가 유의하게 감소되었다. 일부 경우에는 위세척이 유용할 수 있다. 이 약의 과량투여로 인한 임상적으로 심각한 저혈압은 심장과 호흡기능을 자주 모니터링하고, 사지의 위치를 몸체보다 높게 유지하여 혈액등과 같은 순환체액 및 뇨배설량을 충분히 확보하는 등의 적극적인 심혈관계에 대한 보조요법을 필요로 한다. 혈관수축제 사용을 금기하는 특별한 경우가 아니라면, 혈관 긴장력 및 혈압을 회복하는데 혈관수축제가 유용할 수 있다. 칼슘채널저해제의 효과를 반전시키는데 칼슘글루콘산염의 정맥투여가 유용할 수 있다. 암로디핀은 단백결합율이 매우 높으므로 혈액투석은 도움이 되지 않는다. 암로디핀 과다 투여 시 비-심인성 폐부종이 드물게 보고되었다. 이는 지연 발생할 수 있으며(복용 24-48시간 후), 환기 보조가 필요할 수 있다. 관류 및 심박출량 유지를 위한 조기 소생 조치(체액과부하 포함)가 촉진 요인이 될 수도 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="10. 기타">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 발암성]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[암로디핀 0.5, 1.25, 2.5 mg/kg/day을 2년동안 먹이 속에 투여한 랫드 및 마우스에서 발암성의 증거는 나타나지 않았다. 또한, 이 시험에서 투여된 최고용량은 마우스의 최대 내약성용량 (Maximum Tolerating Dose)에 근접하였다 (마우스에서는 mg/m<sup>2</sup>기준으로 임상 최대 권장용량인 10 mg에 근접한 용량, 랫드에서는 임상 최대 권장용량의 2배*).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 돌연변이성]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[돌연변이 시험에서 이 약은 유전자 혹은 크로모솜 수치에 영향을 미치지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 수태능 이상]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10 mg/kg/day 용량까지의 암로디핀 (mg/m<sup>2</sup>기준으로 임상 최대 권장용량인 10 mg의 8배*)으로 처치한 랫드 (교미 전에 수컷은 64일 동안, 암컷은 14일 동안 처치)에서 수태능에 대한 영향은 나타나지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[* 환자의 체중 50 kg 기준]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 건강한 성인에서 암로디핀정 10 mg과 암로디핀구강붕해정 10 mg을 공복상태에서 단회투여시 AUC 및 C<sub>max</sub>가 생물학적으로 동등하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 소아 임상시험 정보]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 약동학]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[만6~17세 고혈압 환자 62명이 투여받은 암로디핀 용량은1일 1.25mg-20mg이었다. 체중 보정한 청소율과 분포용적은 성인과 유사하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 고혈압 임상시험]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[만6-17세 고혈압 환자 268명이 무작위 배정되어 첫 4주동안 암로디핀 2.5mg 또는5mg을 1일1회 투여 받았다. 이후 4주 동안 암로디핀 동일 용량군 또는 위약군에 다시 무작위배정 되었다. 8주 후 암로디핀 2.5mg 또는 5mg을 투여받은 환자 모두 위약보다 수축기혈압이 유의하게 감소하였다. 치료효과 크기를 해석하기는 어렵지만 암로디핀 5mg의 수축기 혈압 변화는 약 5mmHg이고, 암로디핀 2.5mg의 수축기 혈압변화는 3.3 mmHg이었다. 이상 반응은 성인에서 관찰된 것과 유사하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8주를 초과하는 소아에서의 안전성 및 유효성 연구는 수행되지 않았다. 또한 성장과 발달, 심근 성장과 혈관 평활근에 대한 암로디핀의 장기영향은 연구되지 않았다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 아스피린프로텍트

```json
{
  "ITEM_SEQ": "200108429",
  "ITEM_NAME": "아스피린프로텍트정100밀리그람",
  "ENTP_NAME": "바이엘코리아(주)",
  "ITEM_PERMIT_DATE": "20010921",
  "CNSGN_MANUF": "[병포장]Orion Corporation, [정제제조] Bayer Bitterfeld GmbH, [블리스터포장] Bayer Bitterfeld GmbH, [블리스터, 병포장]Bayer HealthCare Manufacturing S.r.l",
  "ETC_OTC_CODE": "일반의약품",
  "CHART": "한쪽 면에 BAYER 식별이 있고, 다른 한쪽 면에는 식별이 없는 흰색의 원형 장용 필름코팅정",
  "BAR_CODE": "8806411002709,8806411002716,8806411002723,8806411002730,8806411002747,8806411002754",
  "MATERIAL_NAME": "총량 : 이 약 1정(137밀리그램)중 \r|성분명 : 아스피린|분량 : 100|단위 : 밀리그램|규격 : EP|성분정보 :",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200108429/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200108429/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200108429/NB",
  "INSERT_FILE": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200108429/II",
  "STORAGE_METHOD": "기밀용기, 1~25℃ 보관\n",
  "VALID_TERM": "제조일로부터 60 개월,제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "98정(14정/PTP 포장 x 7), 500정(50정/PTP 포장 x 10), 1500정/병",
  "EDI_CODE": "641100270",
  "PERMIT_KIND_NAME": "신고",
  "ENTP_NO": "212",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품 및 의약외품 수입업",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20260306",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상의 주의사항, 2026-03-06/사용상의 주의사항, 2025-04-16/성상, 2025-04-16/사용상주의사항변경(부작용포함), 2025-04-15/사용상의 주의사항, 2021-09-17/저장방법 및 사용(유효)기간, 2021-09-17/사용상주의사항변경(부작용포함), 2017-10-24/용법용량변경, 2017-04-04/효능효과변경, 2017-04-04/성상변경, 2015-03-18/사용상주의사항변경(부작용포함), 2012-04-19/사용상주의사항변경(부작용포함), 2010-05-27/사용상주의사항변경(부작용포함), 2008-04-11/사용상주의사항변경(부작용포함), 2007-04-28/저장방법 및 유효기간(사용기간)변경, 2005-09-27/용법용량변경, 2003-06-20/효능효과변경, 2003-06-20/용법용량변경, 2003-01-21/효능효과변경, 2003-01-21",
  "TOTAL_CONTENT": "이 약 1정(137밀리그램)중 \r",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M040355]아스피린",
  "INGR_NAME": "[M040450]옥수수전분|[M117494]메타아크릴산·아크릴산에틸공중합체(1:1) 분산액30%|[M246105]시트르산트리에틸|[M248798]셀룰로오스분말|[M249191]탤크",
  "ATC_CODE": "B01AC06",
  "ITEM_ENG_NAME": "Aspirin Protect Tab. 100mg",
  "ENTP_ENG_NAME": "Bayer korea",
  "MAIN_INGR_ENG": "Aspirin",
  "BIZRNO": "1208100467",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 아스피린프로텍트 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="1. 다음 질환에서 혈전 생성 억제">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 심근경색]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 뇌경색]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 불안정형 협심증]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 관상동맥 우회술(CABG) 또는 경피경관 관상동맥 성형술(PTCA) 후 혈전 생성 억제" />
    <ARTICLE title="3. 고위험군환자(허혈성 심장질환의 가족력, 고혈압, 고콜레스테롤혈증, 비만, 당뇨 등 복합적 위험인자를 가진 환자)에서 심혈관계 위험성 감소" />
  </SECTION>
</DOC>
```

### 아스피린프로텍트 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[성인 1일 1회 1정,]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[의사의 처방 없이 고용량을 복용하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아스피린을 함유하는 제제는 위장관 출혈의 이상반응으로 인하여 공복에 투여하지 않는 것이 일반적이나, 이 제제는 장용정이므로 충분한 물과 함께 식전에 복용할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[출혈의 위험이 있으므로 수술(치과수술 포함)을 하는 경우에는 담당의사에게 아스피린 제제를 복용하고 있음을 알리고 상담을 실시하여야 한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 아스피린프로텍트 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 경고">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[매일 세잔 이상 정기적으로 술을 마시는 사람이 이 약이나 다른 해열진통제를 복용해야 할 경우 반드시 의사 또는 약사와 상의해야 한다. 이러한 사람이 이 약을 복용하면 위장출혈이 유발될 수 있다]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에는 투여하지 말 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약 또는 다른 살리실산 제제에 과민증의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 소화성 궤양 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 아스피린 천식(비스테로이드성 소염진통제 등에 의한 천식발작의 유발) 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 혈우병 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 심한 간장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 심한 신장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 심한 심기능부전 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 출혈 경향이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 일주일 동안 메토트렉세이트 15밀리그람(15mg/주) 이상의 용량을 병용 투여하는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 임신 3기에 해당하는 임부 (7. 임부 및 수유부에 대한 투여 항 참고)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 다음 환자에는 신중히 투여할 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 신장애 환자 또는 심혈관 순환 기능 이상 환자(신혈관 질환, 울혈성 심부전, 체액 감소, 큰 수술, 패혈증 또는 주요 출혈 사고 등)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 간장애 또는 그의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 심기능이상 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 혈액 이상 또는 그 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 기관지천식 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 수술전의 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 3세 이하의 유아]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 진통제, 소염제, 항류마티스제에 대한 과민증 및 다른 알레르기 질환의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 고령자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 항응고제를 병용투여하는 환자 (6. 상호작용 항 참고)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 포도당-6-인산염 탈수소효소(G6PD) 결핍 환자. 이 약이 용혈 및 용혈성 빈혈을 유도할 수 있다. 용혈의 위험을 증가시킬 수 있는 요인은 고용량 투여, 열, 급성감염이다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[기재된 이상약물반응은 아세틸살리실산(아스피린)의 단기, 장기 경구 투여를 포함한 자발적 시판 후 보고에 근거하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 쇼크 : 쇼크 및 아나필락시스양 증상(호흡곤란, 전신홍조, 혈관부종, 두드러기 등) 이 나타나는 경우가 있으므로 충분히 관찰하여 이상이 확인될 경우에는 투여를 중지하고 적절한 처치를 할 것. 이 약은 천식발작을 유발할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 과민증 : 홍반, 간지러움, 코막힘, 심장-호흡기 장애, 때때로 발진, 부종, 두드러기, 비염양 증상, 결막염 등의 과민증상이 나타날 수 있으므로 이러한 증상이 나타날 경우에는 투여를 중지한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 피부 : 드물게 라이엘증후군(중독성표피괴사증), 호산구 증가 및 전신 증상 동반 약물 반응(DRESS 증후군), 스티븐스-존슨증후군(피부점막안증후군), 박탈성 피부염이 나타날 수 있으므로 충분히 관찰하고 이상이 있을 경우에는 투여를 중지하고 적절한 조치를 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 혈액 : 드물게 재생불량성빈혈, 빈혈, 백혈구감소, 혈소판감소, 혈소판기능 저하(출혈시간의 지연) 등이 나타날 수 있으므로 충분히 관찰하고 이상이 있을 경우에는 투여를 중지하고 적절한 조치를 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[중증의 포도당-6-인산염 탈수소효소(G6PD) 결핍 환자에서 용혈 및 용혈성 빈혈이 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 소화기계 : 식욕부진, 가슴쓰림, 위통, 구역, 구토,&nbsp;장 횡격막 질환&nbsp;등의 증상이 나타날 수 있고 장기투여시 위장관에 대한 이상반응 특히 위장출혈, 소화성궤양 및 뚫림(천공)이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 정신신경계 : 귀에서 소리가 남, 귀 먹음, 어지러움, 두통, 흥분 등의 증상이 나타날 수 있으므로 이러한 증상이 나타날 경우에는 용량을 줄이거나 투여를 중지한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 간장 : 드물게 간장애가 나타날 수 있다. 매우 드물게 간 아미노 전이 효소 상승에 따른 일시적인 간손상이 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 신장 : 신장애와 급성신부전이 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 기타 : 과호흡, 대사성 산증 등이 나타날 경우에는 혈중농도가 현저하게 상승될 수 있으므로 용량을 줄이거나 투여를 중지한다. 코니스 증후군(Kounis Syndrome)이 보고된 바 있다. (5. 일반적 주의 항 참조).]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 아세틸살리실산(아스피린)과 라이 증후군과의 인과관계는 명확하지 않으나 관련성이 있다는 역학조사보고가 있으므로 14세 이하의 수두 또는 인플루엔자 환자에는 부득이한 경우에 한하여 신중히 투여하고, 투여후 환자의 상태를 충분히 관찰한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(라이증후군 : 소아에 있어 매우 드물게 수두, 인플루엔자 등의 바이러스성 질환에 뒤이어 심한 구토, 의식장애, 경련(급성뇌부종), 간이외의 장기에 지방 침착, 미토콘드리아변형, GOT, GPT, LDH, CPK의 급격한 상승, 고암모니아혈증, 저프로트롬빈혈증, 저혈당 등의 증상이 단기간에 발현하는 증세로 사망율이 높음)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 소염진통제에 의한 치료는 원인요법이 아닌 대증요법(증상별로 치료하는 방법)임에 유의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 만성질환(만성관절류마티스, 변형성관절증 등)에 사용하는 경우에는 다음 사항을 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 장기투여하는 경우 정기적인 임상검사(요검사, 혈액검사, 간기능검사 등)를 하고 이상이 있을 경우 용량을 줄이거나, 투여중지 등의 적절한 조치를 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 약물요법 이외의 치료법도 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 급성질환에 사용하는 경우에는 다음 사항을 고려한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 급성염증, 동통(통증) 및 발열의 정도를 고려하여 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 원칙적으로 동일한 약물의 장기투여는 피한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 원인요법이 있으면 그것을 실시한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 환자의 상태를 충분히 관찰하고 이상반응의 발현에 유의한다. 과도한 체온강하, 허탈, 사지냉각 등이 나타날 수 있으므로 특히 고열을 수반하는 소아 및 고령자 또는 소모성 질환 환자에 있어서는 투여후 환자의 상태에 충분히 주의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 감염증이 은폐될 수 있으므로 감염에 의한 염증에 대해서 사용하는 경우에는 적절한 항균제를 사용하고 관찰을 충분히 하면서 신중히 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 고령자 및 어린이에 있어서 필요한 최소량으로 신중히 투여하고 이상반응의 발현에 특히 유의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 수술 전 1주 이내에 아세틸살리실산(아스피린)을 투여한 예에서 손실 혈액량의 유의성있는 증가가 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 이 약을 과량 투여할 경우에는 살리실산 중독을 일으키며, 중증일 경우에는 환각, 경련, 혼수, 호흡마비, 순환기장애 등을 일으켜 사망할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 이 약을 심혈관계 또는 다른 용도로 사용할 경우는 의사, 약사와 상의해야 한다. 효능·효과와 다른 용도로 자가 치료할 경우 심한 이상반응이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 이 약은 복용 후 일정 기간 혈소판 응고 억제 작용을 나타내므로 수술 중 또는 수술 후 출혈 경향이 지속될 수 있다(치과 수술 등의 간단한 수술 포함).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 아세틸살리실산(아스피린)은 혈소판 억제 작용으로 인해 출혈의 위험성을 증가시킬 수 있다. 수술 중 출혈, 혈종, 코피, 비뇨생식기 출혈, 잇몸출혈 등의 증상이 관찰된 바 있다. 드물게 또는 매우 드물게 위장관계 출혈, 뇌출혈(특히 조절되지 않는 고혈압 또는 다른 항지혈제와 병용시)이 나타나며 생명을 위협할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[13) 저용량에서 아세틸살리실산(아스피린)은 요산 배설을 감소시켜 통풍의 소인을 가진 환자에서 통풍의 발병을 유발할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[14) 이부프로펜, 나프록센 등 일부 비스테로이드성 소염진통제(NSAIDs)는 아스피린의 혈소판 응집억제 효과를 약화시킬 수 있다. 따라서 아스피린을 복용하는 환자가 비스테로이드성 소염진통제(NSAIDs)를 복용하고자 하는 경우에는 의사와 상의해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[15) 호산구 증가 및 전신 증상 동반 약물 반응(DRESS 증후군): 비스테로이드성 소염제(NSAIDs)를 복용하는 환자에서 호산구 증가 및 전신 증상 동반 약물 반응(DRESS 증후군)이 보고되었다. 이러한 사례 중 일부는 치명적이거나 생명을 위협했다. DRESS 증후군은 항상은 아니지만 일반적으로 열, 발진, 림프절 병증 및/또는 얼굴 종창을 동반한다. 다른 임상 증상으로는 간염, 신장염, 혈액학적 이상, 심근염, 근육염 등을 포함할 수 있다. 때때로 DRESS 증후군의 증상은 급성 바이러스 감염과 유사할 수 있다. 호산구증은 종종 나타난다. 이 장애는 그 발현이 다양하기 때문에 여기에 언급되지 않은 다른 기관계가 관련될 수 있다. 발진이 뚜렷하지 않더라도 열이나 림프절 병증과 같은 과민성의 초기 증상이 나타날 수 있다는 점에 유의하는 것이 중요하다. 이러한 징후나 증상이 나타나면 즉시 이 약을 중단하고 환자를 평가해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[16) 과민반응(코니스 증후군, Kounis Syndrome)의 일부로서 심근경색이 있거나 없는 급성 심장 허혈 사례가 보고되었다. 아세틸살리실산(아스피린) 으로 치료하는 동안 코니스 증후군이 발생하는 경우 이 약을 즉시 중단한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 항응고제, 혈전용해제/다른 혈소판응집억제제, 지혈제 및 당뇨병치료제(인슐린제제, 톨부타미드 등) : 이 약의 효과가 증가되어 출혈에 대한 위험성이 증가될 수 있으므로 용량을 감소시키는 등 신중히 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 요산배설촉진제(벤즈브로마론, 프로베네시드) : 이 약과 병용투여시 요산배설 작용이 억제된다. 치아짓계 이뇨제의 작용을 감소시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 메토트렉세이트 : 비스테로이드성 소염진통제(NSAIDs) 및 이 약과의 병용투여로 신세뇨관에서 메토트렉세이트의 배설이 지연되어 치명적인 메토트렉세이트의 혈액학적 독성이 증가될 수 있으므로 고용량의 메토트렉세이트(15mg/주 이상)는 아세틸살리실산(아스피린)과 병용투여하지 않으며 병용투여하는 경우에는 저용량의 메토트렉세이트와 신중히 투여하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 리튬제제 : 이 약과 병용투여시 리튬의 혈중농도가 상승하여 리튬중독이 나타났다는 보고가 있으므로 병용시에 관찰을 충분히 하고 신중히 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 이부프로펜, 나프록센 등 일부 비스테로이드성 소염진통제(NSAIDs) : 이 약과 병용투여시 아세틸살리실산(아스피린)에 의한 비가역적 혈소판 응집억제 작용이 감소될 수 있다. 이 상호작용의 임상적 관련성은 알려지지 않았다. 심혈관계 질환에 대한 위험이 증가된 환자에게 이 약과 이부프로펜, 나프록센 등 일부 비스테로이드성 소염진통제(NSAIDs)와 병용투여시 아세틸살리실산(아스피린)의 심혈관 보호 효과가 제한될 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 비스테로이드성 소염진통제(NSAIDs) : 이 약과 병용 투여 시 위장관 궤양 및 출혈의 위험성이 증가되거나 신기능이 감소될 수 있으므로 병용 투여하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 선택적 세로토닌 재흡수 억제제(SSRIs) : 이 약과 병용 투여시 상부 위장관 출혈 위험성을 증가시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 디곡신 : 이 약과 병용투여시 신장 배설이 감소되어 디곡신의 혈장 농도가 증가할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 전신 작용 부신피질호르몬 제제(애디슨병 대체요법용 히드로코티손 제외) : 이 약과 병용 투여시 살리실산의 혈중 농도를 감소시킨다. 병용 투여시 위장 출혈 및 궤양 발생이 증가할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 안지오텐신 전환 효소 억제제(ACE inhibitor) : 이 약의 고용량과 병용 투여시 혈관확장성 프로스타글란딘의 억제로 인해 사구체 여과율이 감소하고, 혈압 강하 효과가 감소된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 발프로산 : 이 약과 병용투여시 단백결합 치환으로 인해 발프로산의 독성이 증가한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 알코올 : 이 약과 병용 투여시 위장관 점막 손상이 증가하고, 살리실산과 알코올의 상승효과로 인해 출혈시간이 연장된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[13) 이뇨제 : 이 약의 고용량과 루프계 이뇨제(푸르세미드) 및 티아지드계 이뇨제를 병용투여시 이뇨제의 효과가 감소될 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 임부 및 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 프로스타글란딘 합성 저해는 임신 또는 태아의 발달에 불리한 영향을 줄 수 있다. 역학 연구결과, 임신초기에 프로스타글란딘 합성 저해제 사용으로 인하여 유산 및 기관 결손에 대한 위험성이 증가될 수 있다는 우려가 제기되었다. 이러한 위험성은 투여 용량 및 투여기간에 따라 증가할 것으로 예상된다. 유산 위험성과 아세틸살리실산(아스피린) 복용간의 연관성을 입증할 유효한 자료는 없다. 아세틸살리실산(아스피린)의 기관 결손에 대한 역학 연구결과 일관되지는 않으나, 정중배벽갈림증(gastroschiasis)에 대한 위험성 증가가 배제될 수 없다. 임신초기(1-4개월째)에 이 약을 투여한 14,800쌍의 모자에서 기관결손의 증가는 나타나지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[동물시험에서 생식독성이 나타났다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 1기와 2기에는 반드시 필요한 경우가 아니라면 아세틸살리실산(아스피린) 함유 제제를 투여해서는 안 된다. 임신 2기에 투여 시 동맥관 수축 사례가 보고되었으며 대부분 투여 중단 후 회복되었다. 아세틸살리실산(아스피린) 함유제제를 임신하고자 하는 여성 혹은 임신 1기 및 2기에 투여할 경우, 저용량을 유지해야 하며 가능한 한 최소한의 기간동안만 복용한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 20주부터 아세틸살리실산(아스피린)에 노출된 후에는 동맥관 수축에 대한 산전 모니터링을 고려해야 한다. 동맥관 수축이 발견되면 아세틸살리실산(아스피린) 투여를 중단해야한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 3기 동안 모든 프로스타글란딘 합성 저해제들은 태아의 심폐기관 독성(동맥관의 조기 폐쇄 및 폐고혈압), 신기능 저하(이는 양수과소증(oligohydroamnisis))을 유발할 수 있다. 또한 임신말기에는 산모와 아이에서 출혈시간을 연장시키고, 저용량에서도 항응고작용이 나타날 수 있으며, 자궁 수축이 억제되어 분만이 연장 또는 지연될 수 있다. 따라서 임신 3기에 아세틸살리실산(아스피린)을 투여해서는 안 된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 임신 말기의 랫트에 투여한 시험에서 태자의 동맥관 수축이 보고되어 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 이 약은 유즙으로의 이행이 일어나므로 수유부에는 투여하지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 고령자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[고령자에는 이상반응이 나타나기 쉬우므로 소량부터 투여를 시작하는 등 환자의 상태를 관찰하면서 신중히 투여한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 적용상의 주의(장용피제제에 한함)">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 장용피막을 파손하지 않도록 유의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 탄산수소나트륨, 탄산마그네슘 등의 알칼리제제와 배합하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 가능한 한 습윤하기 쉬운 제제와는 배합하지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="10. 보관 및 취급상의 주의사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 어린이의 손이 닿지 않는 곳에 보관한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 의약품을 원래 용기에서 꺼내어 다른 용기에 보관하는 것은 의약품 오용에 의한 사고 발생이나 의약품 품질 저하의 원인이 될 수 있으므로 원래의 용기에 넣고 꼭 닫아 보관한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 쿠파린(와파린)

```json
{
  "ITEM_SEQ": "200600456",
  "ITEM_NAME": "쿠파린정2밀리그램(와파린나트륨)",
  "ENTP_NAME": "하나제약(주)",
  "ITEM_PERMIT_DATE": "20060103",
  "CNSGN_MANUF": null,
  "ETC_OTC_CODE": "전문의약품",
  "CHART": "백색의 원형 정제\r\n",
  "BAR_CODE": "8806578019008,8806578019015,8806578019022",
  "MATERIAL_NAME": "총량 : 1정(175mg) 중|성분명 : 와파린나트륨|분량 : 2.0|단위 : 밀리그램|규격 : USP|성분정보 :",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200600456/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200600456/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200600456/NB",
  "INSERT_FILE": "",
  "STORAGE_METHOD": "차광기밀용기, 실온(1℃～30℃)보관",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "500정/병",
  "EDI_CODE": "657801900",
  "PERMIT_KIND_NAME": "신고",
  "ENTP_NO": "1371",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20221124",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "제품명, 2022-11-24/사용상주의사항변경(부작용포함), 2022-08-19/사용상주의사항변경(부작용포함), 2018-04-06/사용상주의사항변경(부작용포함), 2017-11-30/사용상주의사항변경(부작용포함), 2017-08-27/사용상주의사항변경(부작용포함), 2017-04-30/사용상의 주의사항, 2009-11-07/사용상주의사항변경(부작용포함), 2009-08-31/용법용량변경, 2009-08-31/사용상주의사항변경(부작용포함), 2007-02-03/용법용량변경, 2007-02-03/효능효과변경, 2007-02-03",
  "TOTAL_CONTENT": "1정(175mg) 중",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M081434]와파린나트륨",
  "INGR_NAME": "[M040450]옥수수전분|[M203374]스테아르산|[M223367]유당수화물|[M223556]스테아르산마그네슘",
  "ATC_CODE": "B01AA03",
  "ITEM_ENG_NAME": "Kufarin Tab. 2mg",
  "ENTP_ENG_NAME": "Hana Pharm. Co., Ltd.",
  "MAIN_INGR_ENG": "Warfarin Sodium",
  "BIZRNO": "1248137632",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 쿠파린(와파린) · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="1. 정맥혈전증의 예방 및 치료" />
    <ARTICLE title="2. 색전성 심방세동의 치료" />
    <ARTICLE title="3. 폐동맥색전증의 예방 및 치료" />
    <ARTICLE title="4. 관상동맥폐색의 보조제" />
  </SECTION>
</DOC>
```

### 쿠파린(와파린) · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[PT/INR 및 CYP2C9, VKORC1 유전자의 특정 유전형(사용상의 주의사항 중 4. 일반적 주의 참조)에 따라 개인별로 차이가 있으나 보통 초기용량은 와파린나트륨으로서 1일 2～5 mg, 유지용량은 1일 2～10 mg이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[고령자나 쇠약환자는 적은 용량이 권장된다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 쿠파린(와파린) · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 다음 환자에는 투여하지 말 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약 또는 이 약의 구성성분에 과민반응 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 출혈 또는 출혈성 질환 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 활동적인 궤양형성 또는 명백한 출혈과 관련되는 출혈경향(위장관, 비뇨생식기, 호흡기, 대장암, 뇌혈관 출혈, 뇌동맥류, 대동맥 박리, 심장막염, 심장막삼출액, 세균성 심내막염) 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 증증 간&#x2022;신질환 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 중증 고혈압 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 최근에 중추신경계, 안과, 큰 개창수술을 한 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 비타민 K 결핍 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 알코올 중독 또는 정신질환 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 척수천자, 주요 국소 및 요부차단마취 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 임부]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 절박유산, 자간증 및 자간전증 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 이 약은 유당을 함유하고 있으므로, 갈락토오스 불내성(galactose intolerance), Lapp 유당분해효소 결핍증(Lapp lactase deficiency) 또는 포도당-갈락토오스 흡수장애(glucose-galactose malabsorption) 등의 유전적인 문제가 있는 환자에게는 투여하면 안된다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에는 신중히 투여할 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 감정불안, 고령자, 허약자, 활동성 결핵, 중증 당뇨병, 위장관궤양 질환의 병력, 월경중, 분만후, 게실염, 대장염, 중등도 고혈압, 중등도 간 및 신질환, 배농관처치 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 출혈성 심부전 환자(이 약에 대해 더욱 민감한 예가 빈번하므로, 이러한 경우에는 용량을 적당히 감량한다.)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 헤파린 유도 혈소판감소증 및 심재성 정맥혈전증 환자(헤파린 치료가 중단되고 이 약 치료가 시작되거나 계속되었을 때 헤파린 유도 혈소판감소증과 심재성 정맥혈전증 환자에서 정맥사지허혈, 괴사와 괴저가 발생했다. 일부 환자에서 해당부위의 절단 또는 사망의 후유증이 있었다.)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 출혈의 위험이 큰 환자]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 혈액계]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(1) 조직 또는 기관으로부터의 치명적이거나 치명적이지 않은 출혈 : 과량투여에 의한 출혈, 잠재성 병변으로 인한 위장관 및 요도관 출혈, 점막하 및 벽내출혈로 인한 마비성 장폐색과 내장장애, 자궁출혈과다, 여성의 유방과 기타 부분의 출혈성 괴사(괴사, 맥관염, 혈전으로 인한 피부 및 피부 조직내 출혈), 부신출혈이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(2) 출혈성 합병증 : 마비, 감각이상, 두통, 가슴&#x2022;배&#x2022;관절&#x2022;근육 또는 기타 통증, 어지러움, 숨이 참, 호흡 또는 연하곤란, 원인불명의 종창, 허약, 저혈압, 원인불명의 쇽으로 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[(3) 백혈구감소증이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 전신 : 드물게 과민/알레르기 반응, 통증, 부종, 무력증, 발열, 두통, 피로, 졸음, 권태감이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 중추 및 말초신경계 : 드물게 어지러움, 추위와 오한을 포함하는 한랭못견딤증이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 소화기계 : 드물게 구역, 설사, 구토, 경련을 포함하는 복통, 복부팽만이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 간 및 담도계 : 드물게 간효소의 상승, 간염, 황달, 담즙정체성 간손상이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 피부 및 부속기계 : 피부와 다른 조직의 괴사, 칼시필락시스, 드물게 탈모증, 발진, 가려움증, 두드러기, 큰 발진을 포함하는 피부염이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 혈관계 : 드물게 전신 콜레스테롤 미세색전형성, 보라색 발가락 증후군(purple toes syndrome), 혈관염이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 감각기계 : 감각이상, 드물게 미각도착증이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 신장 및 비뇨기계 : 항응고제 관련 신장병증이 나타날 수 있다(‘일반적 주의’항 참조).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 장기투여 : 장기치료와 관련하여 드물게 기관 또는 기관기관지의 석회화가 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 기타 : 지속발기증이 나타날 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) PT/INR 또는 다른 적당한 응고시험의 주기적인 검사는 필수적이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 와파린의 투여량은 각 환자의 임상적 특성(연령, 성별, 체표면적, CYP2C9, VKORC1 유전자의 특정 유전형 등)을 고려하여 조절할 수 있다. 특히 CYP2C9, VKORC1 효소의 활성에 영향을 미치는 특정 유전형은 와파린 유지용량의 증가 및 감소와 관련이 있다. 와파린 유지요법을 받고 있는 한국인 환자 565명을 분석한 결과 VKORC1 유전자의 특정 유전형(1173C&gt;T의 C 및 3730G&gt;A의 A유전형)을 지닌 환자의 경우 와파린 유지용량이 증가하고, CYP2C9 유전자의 특정 유전형[42614A&gt;C (*3)의 C유전형]을 지닌 환자의 경우 와파린 유지용량이 감소하는 경향을 보였다 (표1).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[[표 1] 유전형별 와파린 유지용량]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<tbody> 
 <tr> 
  <td colspan="2" style="background-color:transparent; height:18.5pt; width:134.45pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">유전형</p> </td> 
  <td style="background-color:transparent; border-color:black black black #000000; height:18.5pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">와파린 유지용량</p> </td> 
 </tr> 
 <tr> 
  <td rowspan="3" style="background-color:transparent; border-color:#000000 black black; height:20.3pt; width:92.85pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">VKORC1</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1173C&gt;T</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">TT</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.5±1.4 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">TC</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.2±1.6 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">CC</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">5.0±1.4 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td rowspan="3" style="background-color:transparent; border-color:#000000 black black; height:20.3pt; width:92.85pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">VKORC1</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3730G&gt;A</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">GG</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.5±1.4 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">GA</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:20.3pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.1±1.5 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:17.5pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">AA</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:17.5pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">5.1±1.2 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td rowspan="2" style="background-color:transparent; border-color:#000000 black black; height:18.45pt; width:92.85pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">CYP2C9</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">42614A&gt;C</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:18.45pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">AA</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:18.45pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.7±1.4 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:17.5pt; width:41.6pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">AC</p> </td> 
  <td style="background-color:transparent; border-color:#000000 black black #000000; height:17.5pt; width:115.2pt"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.5±1.0 ㎎/day</p> </td> 
 </tr> 
 <tr> 
  <td colspan="3" style="background-color:transparent; height:29.05pt; width:249.65pt"> <p style="margin-left:0cm; margin-right:0cm">※ 각 유전형별 와파린 유지용량은 통계적으로 유의한 차이를 보였음(P&lt;0.001).</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 이 약은 효과가 강력하고 오래 지속되며 축적성이 있으므로 출혈 위험이 있을 때는 주의해서 투여하고, 출혈 시에는 즉시 투여를 중지하고 용량은 프로트롬빈 시간에 따라 조절한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 경구용 항응고제 치료중의 출혈이 항상 프로트롬빈 시간과 관련되는 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 다음 인자에 의해 이 약의 항응고 작용이 변화될 수 있다. : 비타민 K, 지방, 야채류 섭취, 신생아의 비타민 K 결핍, 비타민 C 결핍, 발열, 알코올 중독, X선 치료, 설사로 인한 비타민 K의 큰 손실 및 장에서의 소량 흡수]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 외상을 초래할 수 있는 활동 또는 운동을 피한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 칼시필락시스는 사망률이 높은 피부 괴사를 동반한 혈관 석회화의 드문 증상이다. 투석을 하는 말기 신장애 환자이거나 단백질 C 또는 S 결핍, 고인산혈증, 고칼슘혈증 또는 저알부민혈증과 같은 위험인자를 가진 환자에서 주로 관찰되었다. 칼시필락시스 사례는 드물게 신장애가 없는 와파린을 투여한 환자에서도 보고되었다. 칼시필락시스가 진단된 경우에는 적절한 치료를 시작하고 와파린 치료 중단을 고려해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 사구체의 무결성(integrity)이 변경되거나 신장 질환의 이력이 있는 환자에게 과도한 항응고 및 혈뇨 발생과 관련된 급성 신부전이 발생할 수 있다. 몇 건의 사례는 기존에 신장 질환이 없던 환자에게서 보고되었다. 치료 효과를 보이는데 필요한 양 이상의 INR(국제 표준화 비율) 수치 및 혈뇨(미세혈뇨 포함)가 있는 환자에게 신기능 평가를 포함하여 면밀한 관찰이 권고된다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 다음 약물과 병용 시 이 약의 작용을 증가시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[페닐부타존, 옥시펜부타존, 디아족사이드, 클로랄하이드레이트, 메페남산, 에타크리닉산, 날리딕스산, 퀴닌, 퀴니딘, 살리실산염, 메칠치오우라실, 프로필치오우라실, 페니라미돌, 디설피람, 덱스트로티록신, 클로피브레이트, 글루카곤, 클로람페니콜, 노르트립틸린, 단백동화스테로이드제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 다음 약물과 병용 시 이 약의 작용을 감소시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[바르비탈류(페노바르비탈 등), 글루테치미드, 메프로바메이트, 리팜핀, 에트클로르리늄, 그리세오풀빈, 페니토인, 경구용 피임제, 부신피질스테로이드제, 부신피질자극호르몬]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 이 약과 페니토인을 병용투여하는 환자는 페니토인의 독성발현에 대해 면밀히 관찰해야 하며 반드시 프로트롬빈 시간을 자주 측정하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 쿠마린계 항응고제는 톨부타미드의 저혈당 효과를 높여주며, 클로르프로파미드 및 페노바르비탈의 혈청치를 상승시키는 것으로 나타났다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 비스테로이드소염제는 혈소판 응집을 저해할 수 있고, 위장관 출혈, 소화성 궤양형성 또는 천공을 초래할 수 있으므로 비스테로이드소염제(아스피린 포함)와 병용 시에는 항응고 용량의 변화와 관련한 주의깊은 관찰이 요구된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 헤파린과 병용 시에는 최소한 정맥주사 5시간 이후, 피하주사 24시간 이후에 이 약을 투여해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 이 약과 아졸계 항진균제(미코나졸, 플루코나졸, 보리코나졸, 이트라코나졸 등)을 병용투여하는 환자에게 이 약의 효과가 증가되어 현저한 INR(International Normalized Ratio, 국제 정상화 비율) 상승이 보고되었다. 이 약으로 치료를 시작하기 전에 환자가 아졸계 항진균제를 투여하고 있는지 확인해야 한다. 아졸계 항진균제와 병용투여하는 경우에는 프로트롬빈 시간 측정과 응고시험 검사 횟수의 증가와 같은 적절한 조치를 취하면서 신중하게 투여하도록 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 임부 및 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약은 경구투여시 태반 통과로 태아의 출혈 또는 자궁내 사망, 형성부전 및 점상 연골 발육부전 등 선천성 기형을 초래한다는 보고가 있으므로 임부 또는 임신하고 있을 가능성이 있는 여성에게는 투여하지 않는 것이 바람직하다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약은 모유를 통해 영아에게 전달되며 예기치 않은 출혈을 일으킬 수 있으므로 충분히 관찰해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 소아에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[무작위 통제된 임상시험에서 18세 이하의 소아환자에 대한 안전성 및 유효성은 확립되어 있지 않다. 소아환자에서 치료상 PT/INR의 달성과 유지의 어려움이 보고되었다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 고령자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[60세 이상 환자에서 이 약의 항응고 효과에 대해 PT/INR 반응이 예상보다 더 크게 나타날 수 있으므로 고령자에 투여시 특히 주의한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 과량투여시의 처치">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 증상]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[의심되거나 명백한 이상출혈, 예를들어, 혈뇨, 과잉 월경출혈, 흑색변, 점상출혈, 과잉 타박상 또는 얕은 손상으로부터의 지속적인 모세혈관출혈 증상들은 안전한 수위를 넘은 항응고의 초기 소견이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 처치]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[출혈의 유무와 관계없이 과잉 항응고는 이 약의 중단과 필요하다면 비타민 K<sub>1</sub>의 투여에 의해 조절될 수 있으나, 간혹 전혈의 수혈이 바람직할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[프로트롬빈 활동이 정상의 15% 이하로 저하되거나 출혈시에는 이 약의 투여를 일시적으로 중단한다. 임상상태가 보장된다면 비타민 K<sub>1</sub>을 소규모 출혈시에는 1～5mg, 대규모 출혈시에는 20～45mg을 정맥주사로 천천히 투여할 수 있다. 비타민 K를 사용할 때 항응고제 치료를 악화시키므로 비타민 K는 투여시 주의해야 한다. 과응고 상태는 프로트롬빈 시간의 급속한 전도를 야기시킨다는 보고가 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[중증 출혈의 응급상황인 경우 200～500mL의 전혈이나 신선 동결혈장 또는 제 Ⅸ인자 복합체의 투여로 혈액응고인자를 정상으로 회복시킬 수 있다. 혈액 또는 혈장의 주입은 심질환 환자나 고령환자에서 폐부종을 피하기 위해 주의깊게 모니터링해야 한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 리리카

```json
{
  "ITEM_SEQ": "200511057",
  "ITEM_NAME": "리리카캡슐75밀리그램(프레가발린)",
  "ENTP_NAME": "비아트리스코리아(주)",
  "ITEM_PERMIT_DATE": "20050614",
  "CNSGN_MANUF": "Pfizer Manufacturing Deutschland GmbH",
  "ETC_OTC_CODE": "전문의약품",
  "CHART": "흰색 또는 연한 노란색을 띄는 흰색의 분말이 든 상부 적갈색, 하부 흰색의 경질 캡슐제",
  "BAR_CODE": "8800734002002,8800734002019,8806489002403,8806489002410,8806489002427,8806489002434",
  "MATERIAL_NAME": "총량 : 1캡슐 중 100밀리그램|성분명 : 프레가발린|분량 : 75.00|단위 : 밀리그램|규격 : EP|성분정보 :",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200511057/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200511057/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200511057/NB",
  "INSERT_FILE": "",
  "STORAGE_METHOD": "기밀용기, 실온(15-30℃)보관",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "30캡슐/병",
  "EDI_CODE": "073400200",
  "PERMIT_KIND_NAME": "허가",
  "ENTP_NO": "933",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "신약",
  "INDUTY_TYPE": "의약품 및 의약외품 수입업",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20261215",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상의 주의사항, 2026-12-15/용법·용량, 2026-12-15/사용상주의사항변경(부작용포함), 2025-03-18/사용상의 주의사항, 2024-03-11/사용상주의사항변경(부작용포함), 2022-11-19/사용상의 주의사항, 2022-11-08/용법·용량, 2022-11-08/효능·효과, 2022-11-08/사용상의 주의사항, 2022-04-14/사용상주의사항변경(부작용포함), 2021-06-09/사용상주의사항변경(부작용포함), 2019-12-30/사용상주의사항변경(부작용포함), 2017-05-11/사용상주의사항변경(부작용포함), 2017-02-28/용법용량변경, 2017-02-28/사용상주의사항변경(부작용포함), 2017-01-19/사용상주의사항변경(부작용포함), 2016-05-14/사용상주의사항변경(부작용포함), 2014-10-13/용법용량변경, 2014-10-13/제품명칭변경, 2014-10-13/사용상주의사항변경(부작용포함), 2013-03-06/사용상주의사항변경(부작용포함), 2012-11-04/사용상주의사항변경(부작용포함), 2011-10-18/사용상주의사항변경(부작용포함), 2010-08-25/사용상주의사항변경(부작용포함), 2009-11-07/사용상주의사항변경(부작용포함), 2009-03-04/사용상주의사항변경(부작용포함), 2009-02-28/사용상주의사항변경(부작용포함), 2008-09-26/사용상주의사항변경(부작용포함), 2008-04-18/사용상주의사항변경(부작용포함), 2007-11-09/용법용량변경, 2007-11-09/효능효과변경, 2007-11-09/사용상주의사항변경(부작용포함), 2007-05-07/용법용량변경, 2007-05-07/효능효과변경, 2007-05-07/사용상주의사항변경(부작용포함), 2006-09-28",
  "TOTAL_CONTENT": "1캡슐 중 100밀리그램",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M102323]프레가발린",
  "INGR_NAME": "[M040450]옥수수전분|[M086725]유당일수화물|[M105870](상)적갈색(하)흰색캡슐|[M239948]탈크",
  "ATC_CODE": "N03AX16",
  "ITEM_ENG_NAME": "Lyrica Cap. 75mg",
  "ENTP_ENG_NAME": "Viatris",
  "MAIN_INGR_ENG": "Pregabalin",
  "BIZRNO": "3158601434",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 리리카 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="1. 성인에서 말초와 중추 신경병증성 통증의 치료" />
    <ARTICLE title="2. 뇌전증">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[성인에서 이차적 전신증상을 동반하거나 동반하지 않은 부분발작의 보조제]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 섬유근육통의 치료" />
  </SECTION>
</DOC>
```

### 리리카 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="이 약은 프레가발린으로서 1일 총 투여용량을 1일 2회로 나누어 음식물과 상관없이 경구 투여한다. 이 약은 주로 신장으로 배설되므로, 신기능이 저하된 환자에 대해서는 용량이 조절되어야 한다. (‘5. 신기능 장애환자’항 참고)" />
    <ARTICLE title="1. 신경병증성 통증">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[1) 말초 신경병증성 통증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[성인: 이 약은 시작용량으로 1일 150 mg을 투여할 수 있다. 개개 환자에서의 반응과 내약성에 근거하여 3일 내지 7일 후에 1일 300 mg까지 증량할 수 있다. 필요하다면, 이후 7일 간격으로 1일 최대 600 mg까지 증량할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[2) 중추 신경병증성 통증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[성인: 이 약은 시작용량으로 1일 150 mg을 투여할 수 있다. 개개 환자에서의 반응과 내약성에 근거하여 1주일 후에 1일 300 mg까지 증량할 수 있다. 추가로 1주일 후에 목표 1일 용량인 600 mg까지 증량할 수 있다. 목표 1일 용량에서 내약성을 나타내지 않을 경우 용량 감소가 고려될 수 있다. (‘4. 투여의 중단’항 참고)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 뇌전증">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[성인: 이 약은 시작용량으로 1일 150 mg을 투여할 수 있다. 개개 환자에서의 반응과 내약성에 근거하여 일주일 후에 1일 300 mg까지 증량할 수 있다. 필요하다면, 이 후 7일 간격으로 1일 최대 600 mg까지 증량할 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 섬유근육통">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[섬유근육통에 대한 이 약의 권장 용량은 1일 300 mg-450 mg 이다. 이 약은 시작 용량으로 75 mg씩 1일 2회 (1일 150 mg)를 투여하며, 유효성과 내약성에 근거하여 1주일 이내에 150 mg씩 1일 2회 (1일 300 mg) 까지 증량할 수 있다. 1일 300 mg의 용량에서 충분한 유익성을 경험하지 못한 환자의 경우에는 1주일 이내에 225 mg씩 1일 2회 (1일 450 mg)까지 증량할 수 있다. 1일 600 mg의 용량에서도 임상 연구가 실시되었으나, 이 용량에서의 부가적인 유익성이나 충분한 내약성에 대한 증거는 없다. 용량 의존적인 이상반응을 고려하면, 1일 450 mg을 초과하는 용량 투여는 권장되지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 투여의 중단">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[현재의 임상적 경험에 따르면, 이 약을 중단할 때에는 적어도 1주일 이상의 간격을 두고 개별 환자의 투여요법 및 유효 치료용량에 도달하는 데 소요된 기간을 고려하여 점진적으로 감량하여 중단하는 것이 권고된다. (사용상의 주의사항 3. 다음 환자에는 신중히 투여할 것 참조)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 신기능 장애환자">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[이 약은 전신순환을 거친 후 미변화체의 형태로 주로 신장으로 배설된다. 이 약의 클리어런스는 크레아티닌 클리어런스에 직접적인 영향을 받으므로, 신기능이 저하된 환자에서의 용량감소는 크레아티닌 클리어런스에 근거하여 개별화되어야 한다. 크레아티닌 클리어런스 [표1]는 아래의 공식에 의해 결정된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[<img src="data:image/png;base64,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" />]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 혈액투석에 의해 혈장에서 효과적으로 제거된다. (4시간 이내에 50%정도). 혈액투석을 하는 환자에서 프레가발린의 1일 투여용량은 신기능에 근거하여 조정되어야 한다. 신기능에 따른 1일 투여용량 외에 매 4시간 마다 혈액투석을 실시한 후에는 추가로 보충 용량을 즉시 투여하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[[표1]. 신기능에 근거한 프레가발린의 용량 적용]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<tbody> 
 <tr> 
  <td rowspan="2" style="height:39pt; width:131.45pt"> <p style="margin-left:10pt">크레아티닌 클리어런스</p> <p style="margin-left:10pt">(CLcr), (mL/min)</p> </td> 
  <td colspan="2" style="height:11pt; width:189.3pt"> <p style="text-align:center">프레가발린의 1일 총 투여량a</p> </td> 
  <td rowspan="2" style="height:39pt; width:97.5pt"> <p style="text-align:center">투여방법</p> </td> 
 </tr> 
 <tr> 
  <td style="height:28pt; width:95.35pt"> <p style="text-align:center">시작용량</p> <p style="text-align:center">(mg/일)</p> </td> 
  <td style="height:28pt; width:93.95pt"> <p style="text-align:center">최대용량</p> <p style="text-align:center">(mg/일)</p> </td> 
 </tr> 
 <tr> 
  <td style="height:11pt; width:131.45pt"> <p style="margin-left:10pt">≥60</p> </td> 
  <td style="height:11pt; width:95.35pt"> <p style="text-align:center">150</p> </td> 
  <td style="height:11pt; width:93.95pt"> <p style="text-align:center">600</p> </td> 
  <td style="height:11pt; width:97.5pt"> <p style="text-align:center">BID or TID</p> </td> 
 </tr> 
 <tr> 
  <td style="height:11pt; width:131.45pt"> <p style="margin-left:10pt">≥30-＜60</p> </td> 
  <td style="height:11pt; width:95.35pt"> <p style="text-align:center">75</p> </td> 
  <td style="height:11pt; width:93.95pt"> <p style="text-align:center">300</p> </td> 
  <td style="height:11pt; width:97.5pt"> <p style="text-align:center">BID or TID</p> </td> 
 </tr> 
 <tr> 
  <td style="height:11pt; width:131.45pt"> <p style="margin-left:10pt">≥15-＜30</p> </td> 
  <td style="height:11pt; width:95.35pt"> <p style="text-align:center">25-50</p> </td> 
  <td style="height:11pt; width:93.95pt"> <p style="text-align:center">150</p> </td> 
  <td style="height:11pt; width:97.5pt"> <p style="text-align:center">QD or BID</p> </td> 
 </tr> 
 <tr> 
  <td style="height:11pt; width:131.45pt"> <p style="margin-left:10pt">＜15</p> </td> 
  <td style="height:11pt; width:95.35pt"> <p style="text-align:center">25</p> </td> 
  <td style="height:11pt; width:93.95pt"> <p style="text-align:center">75</p> </td> 
  <td style="height:11pt; width:97.5pt"> <p style="text-align:center">QD</p> </td> 
 </tr> 
 <tr> 
  <td colspan="4" style="height:11pt; width:418.25pt"> <p style="margin-left:10pt">혈액투석 이후의 용량 추가</p> </td> 
 </tr> 
 <tr> 
  <td style="height:11pt; width:131.45pt"> <p>&nbsp;</p> </td> 
  <td style="height:11pt; width:95.35pt"> <p style="text-align:center">25</p> </td> 
  <td style="height:11pt; width:93.95pt"> <p style="text-align:center">100</p> </td> 
  <td style="height:11pt; width:97.5pt"> <p style="text-align:center">단회용량 b</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[TID = 1일 총 투여량을 3회로 나누어 투여]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[BID = 1일 총 투여량을 2회로 나누어 투여]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[QD = 1일 1회 투여]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[a: 1일 총 투여용량 (mg/일)은 투여방법에 명시된 바와 같이 나누어서 투여하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[b: 추가 용량은 단회로 추가 투여되는 용량을 말한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 간기능 장애환자">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[간기능 장애환자에서의 용량조정은 필요치 않다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 소아 및 청소년 환자">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[만 12세 미만의 소아와 만 12-17세의 청소년 환자에 대하여 안전성 및 유효성 자료가 충분하지 않으므로, 투여는 권장되지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 고령자 (만 65세 이상)">
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[신기능이 저하된 고령자의 경우에는, 용량 감소가 필요할 수도 있다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 리리카 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 경고">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 자살충동과 자살행동]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 항뇌전증약을 복용한 환자에서 자살충동 또는 자살행동을 보이는 위험성이 증가되므로 항뇌전증약을 치료받은 환자는 자살충동 또는 자살행동, 우울증의 발현 또는 악화 및 기분과 행동의 비정상적 변화에 대하여 모니터링되어야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 항뇌전증약을 처방받는 뇌전증과 다른 많은 질병은 그 자체가 이환 및 사망, 치료기간 동안의 자살충동과 자살행동의 위험성증가와 관련된다. 따라서 처방자는 항뇌전증약 처방시 환자의 치료기간 동안 자살충동 또는 자살행동과 치료될 질병간의 연관성 유무 및 이 약의 유효성을 함께 고려한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에는 투여하지 말 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 프레가발린 또는 이 약의 성분에 과민한 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약은 유당을 함유하고 있으므로, 갈락토오스 불내성 (galactose intolerance), Lapp 유당분해효소 결핍증 (Lapp lactase deficiency) 또는 포도당-갈락토오스 흡수장애 (glucose-galactose malabsorption) 등의 유전적인 문제가 있는 환자에게는 투여하면 안 된다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 다음 환자에는 신중히 투여할 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 당뇨환자: 최근 프레가발린의 투여로 체중이 증가된 당뇨환자는 혈당강하제의 용량 조정이 필요할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 혈관부종을 포함한 과민반응이 시판 후 경험에서 보고된 바 있다. 안면, 입주위 및 상기도 부종과 같은 혈관부종의 증상이 나타난 경우에는 즉시 프레가발린을 중단해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 고령자: 프레가발린의 투여는 고령의 환자에서 우연한 상해의 빈도를 증가시킬 수 있는 어지러움 및 졸음과 연관되었다. 시판 후 조사에서 의식 소실, 혼돈, 정신 장애가 보고된 바 있다. 따라서 이 약의 잠재적인 효과에 익숙해질 때까지 주의하도록 환자에게 주지 시켜야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 시판 후 경험에서, 프레가발린을 투여한 환자에서 일시적 시야흐림과 시력의 다른 변화가 보고되었다. 프레가발린의 중단으로 이러한 증상이 사라지거나 개선될 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 프레가발린을 보조제로서 투여하여 발작을 조절한 후 프레가발린을 단독요법으로 투여하기 위해 병용중인 항뇌전증약을 중단한 경험에 대한 자료는 충분치 않다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 이 약의 투여를 갑작스럽게 중단하면 안 된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[프레가발린을 단기간 또는 장기간 치료하다 중단한 후에, 일부 환자에서 금단 증상이 관찰되었다. 프레가발린 용량 감량 중에도 금단 증상이 보고된 바 있다. 불면증, 두통, 구역, 불안, 설사, 인플루엔자유사증후군, 안절부절, 우울, 자살 생각, 통증, 발작, 다한증 및 어지러움과 같은 금단 증상이 관찰되었다. 이 약을 중단할 때에는 적어도 1주일 이상의 간격을 두고 개별 환자의 투여요법 및 유효 치료용량에 도달하는 데 소요된 기간을 고려하여 점진적으로 감량하여 중단하는 것이 권고된다. (용법·용량 4. 투여의 중단 참조)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 프레가발린은 약물 남용과 관련된 수용체에 작용한다고 알려져 있지 않다. 하지만 시판후 자료에서 오용 및 남용, 의존 사례들이 보고되었다. 다른 모든 CNS 활성 약물과 마찬가지로, 환자들의 약물 남용 및/또는 정신 장애 병력을 주의 깊게 검토해야 한다. 약물 남용 이력이 있는 환자는 프레가발린 남용 위험이 더 높을 수 있으므로 이 약의 투여 시 특히 주의해야 한다. 프레가발린을 투여한 환자들에게 약물 오용, 남용, 또는 의존(예, 내성의 발전, 투여용량 증량, 약물추구 행위)의 징후 및 증상이 나타나는지 관찰해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 신기능 장애에 대한 약물 중단의 효과가 체계적으로 연구된 바는 없으나, 프레가발린의 중단이나 용량 감소 후에 신기능이 개선되었다는 보고가 있었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 프레가발린 노출과 울혈성 심부전 사이에 인과 관계가 확인된 바는 없으나, 시판후 조사에서 프레가발린을 투여한 일부 환자의 울혈성심부전이 보고된 바 있다. 임상적으로 유의한 심장 또는 말초혈관 질환이 없는 환자에 대한 단기 시험에 의하면, 고혈압이나 울혈성심부전 같은 심혈관계 합병증과 말초성 부종 사이에 명백한 관련이 나타나지 않았다. 중증의 울혈성심부전 환자에 대한 자료가 충분치 않으므로 이러한 환자들에게는 신중히 투여해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 이 약과 아편유사 진통제를 병용투여 시, 중추신경계 억제 위험성이 있으므로 주의한다. 아편유사 진통제 사용자군에 대한 관찰연구에서, 이 약과 아편유사 진통제를 병용투여하는 환자들이 아편유사 진통제 단독투여시 보다 아편유사 진통제 관련 사망의 위험이 더 높았다 (보정된 오즈비 (aOR): 1.68, 95%신뢰구간: 1.19-2.36).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 이 약 사용과 관련하여 중증 호흡 억제가 보고되었다. 호흡 기능 저하, 호흡기 또는 신경계 질환, 신장 장애 및 고령자는 이러한 중증 이상 반응을 경험할 위험이 더 높을 수 있다. 이러한 환자에게는 용량 조정이 필요할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 가임 여성/피임: 임신 첫 삼분기(임신 초기 3개월 이내)에 이 약을 투여 시 태아에게 주요 선천성 기형이 발생할 수 있다. 이 약은 산모에 대한 유익성이 태아에 대한 잠재적 위험성을 명확하게 상회하지 않는 한 임부에 투여하지 않는다. 가임 여성에 투여 시 효과적인 피임법을 사용해야 한다(7. 임부&nbsp;및 수유부에 대한 투여 참조).]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약의 임상프로그램에서는 12,000명 이상의 환자들에게 약물이 투여되었으며, 이 중 7,000명 이상의 환자들은 이중맹검, 위약대조 임상시험에 참여한 환자들이었다. 가장 흔하게 보고된 이상반응은 어지러움 및 졸음이었고, 이상반응은 대체로 경증에서 중등도로 나타났다. 모든 대조임상시험에서 이상반응으로 인한 투여의 중단은 프레가발린을 투여한 환자의 14%, 위약을 투여한 환자의 5%에서 나타났다. 투여의 중단을 가져온 가장 흔한 이상반응은 어지러움 및 졸음이었다. 임상 시험들의 통합 분석 (pooled analysis)에서 약물 관련으로 선택된 이상반응을 아래의 표에 기관계(SOC) 및 빈도에 따라 기재하였다. 이런 용어들의 빈도는 임상시험자료 중 모든 인과관계가 있는 이상반응에 기초하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[-매우 흔하게: ≥1/10]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[-흔하게: ≥1/100, &lt;1/10]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[-흔하지 않게: ≥1/1000, &lt;1/100]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[-드물게: &lt;1/1000]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아래의 표에 기재된 이상반응은 기저질환 및/혹은 병용약물과 연관되어 나타날 수도 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[[표 2] 임상시험 경험에서의 이상반응]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<tbody> 
 <tr> 
  <td> <p>기관계(SOC)</p> </td> 
  <td> <p>이상반응</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>감염</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>코인두염</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>혈액 및 림프계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>중성구감소증</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>대사 및 영양</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>식욕증가</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>식욕부진, 저혈당</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>정신계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>혼돈, 방향감장애, 자극과민성, 우울, 다행감, 성욕감소, 불면증</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>이인증, 성감이상증, 안절부절, 초조, 기분동요, 감정저하, 감정상승, 적절한 용어 찾기의 어려움, 환각, 비정상적인 꿈, 성욕증가</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>공황발작, 억제불능, 무감동</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>신경계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>매우 흔하게</p> </td> 
  <td> <p>어지러움, 졸음</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>실조, 운동협조이상, 평형장애, 기억상실, 주의력 장애, 기억력 장애, 떨림, 구음장애, 감각이상, 감각저하, 진정, 졸음증</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>인지력장애, 안구진탕, 언어장애, 간대성근경련, 반사저하, 운동이상, 정신운동성 과민, 체위성어지러움, 지각과민, 작열감, 활동떨림, 실신</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>혼미, 운동저하증, 후각이상, 미각소실, 필기장애</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>눈</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>시야흐림, 복시</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>간접시 상실(주변시력상실), 시야장애, 시야결손, 광시증, 안구건조, 안구종창, 시력감소, 안구통증, 눈피로, 눈물분비증가, 안구자극</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>산동, 진동시, 시야의 심도인지 변화, 사시, 시야 밝음(brightness)</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>귀 및 미로</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>현훈</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>청각과민증</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>심장계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>1도 방실차단, 빈맥, 동성서맥</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>동성빈맥, 동성부정맥</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>혈관계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>저혈압, 고혈압, 홍조, 안면홍조, 말초 냉증</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>호흡기계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>호흡곤란, 비출혈, 기침, 비울혈, 비염, 코골이</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>인후긴장, 비강건조</p> </td> 
 </tr> 
 <tr> 
  <td>알수 없음</td> 
  <td>호흡 억제</td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>소화기계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>구토, 복부팽만, 변비, 구강건조, 고창(방귀)</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>타액분비과다, 역류성식도염, 구강감각 저하</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>복수, 연하곤란, 췌장염</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>피부 및 피하조직</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>발한, 구진상 발진, 두드러기</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>식은땀</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>근골격계 및 결합조직</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>근육경련, 관절통, 등통증, 사지통증, 자궁경부경련</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>관절종창, 근육통, 근육연축, 목의 통증, 근육경직</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>횡문근융해</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>신장 및 비뇨기계</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>배뇨장애, 요실금</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>요감소, 신부전</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>생식계 및 유방</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>발기부전, 사정지연, 성기능장애, 월경통</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>무월경, 유방통, 유방분비물, 유방비대</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>전신이상 및 투여 부위</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>말초부종, 부종, 보행이상, 넘어짐, 취한느낌, 느낌이상, 피로</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>흉부조임감, 전신부종, 통증, 발열, 오한, 무력, 갈증</p> </td> 
 </tr> 
 <tr> 
  <td colspan="2"> <p>검사</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하게</p> </td> 
  <td> <p>체중증가</p> </td> 
 </tr> 
 <tr> 
  <td> <p>흔하지 않게</p> </td> 
  <td> <p>알라닌 아미노트란스페라제(ALT) 증가, 혈중 크레아틴 포스포키나제 증가, 아스파테이트 아미노트란스페라제(AST) 증가, 혈당 증가, 혈소판 수치 감소, 혈중 칼륨 감소, 체중감소</p> </td> 
 </tr> 
 <tr> 
  <td> <p>드물게</p> </td> 
  <td> <p>혈중 크레아티닌 증가, 백혈구 수치 감소</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 시판 후 조사에서 나타난 이상반응]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 국외 시판 후 경험]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 면역계: 흔하지 않게: 과민성, 드물게: 혈관부종, 알레르기 반응]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 신경계: 매우 흔하게: 두통, 흔하지 않게: 의식 소실, 정신 장애]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 눈: 드물게: 각막염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 심장: 드물게: 울혈성 심부전]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 호흡기계: 드물게: 폐부종]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 소화기계: 흔하게: 구역, 설사, 드물게: 혀부종]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 피부 및 피하조직: 흔하지 않게: 안면 부종, 가려움, 드물게: 스티븐스-존스 증후군, 독성표피괴사용해]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 신장 및 비뇨기계: 드물게: 요저류]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 생식계 및 유방: 드물게: 여성형 유방증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 전신이상 및 투여부위: 흔하지 않게: 권태]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[빈도불명의 쇼크, 아나필락시스 유사 증상, 피부점막안증후군(스티븐스-존스 증후군), 다형홍반이 나타날 수 있으므로 잘 관찰하고, 이상이 확인되는 경우에는 투여를 중지하고 적절한 조치를 취한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 국내 시판 후 조사 결과]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[국내에서 재심사를 위하여 6년 동안 3,926명을 대상으로 실시한 사용성적조사 결과 인과관계에 상관없이 유해사례 발현율은 4.96%(195명/3,926명, 262건)로 보고되었고, 이 중 이 약과 인과관계를 배제할 수 없는 약물유해반응 발현율은 4.30%(169명/3,926명, 226건)이었다. 졸음이 1.73%(68명/3,926명, 68건)로 가장 많았고, 어지러움 1.71%(67명/3,926명, 67건), 구강건조 0.53%(21명/3,926명, 21건), 부종 0.31%(12명/3,926명, 12건), 현훈 0.18%(7명/3,926명, 7건), 구토, 말초부종이 각각 0.13%(5명/3,926명, 5건), 떨림, 경련악화가 각각 0.10%(4명/3,926명, 4건)순으로 나타났으며 그 밖에 0.1% 미만으로 보고된 약물유해반응을 기관별로 분류하면 다음과 같다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 전신: 피로, 무력, 보행이상]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 정신계: 성욕감소, 수면장애, 불면증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 신경계: 운동실조, 구어장애, 감각이상, 기억력장애, 주의력 장애]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 소화기계: 변비, 위장장애, 혈변]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 신장 및 비뇨기계: BUN증가, 요실금, 배뇨곤란]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 생식계 유방: 발기부전]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 대사 및 영양: 저혈당, 식욕증가]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 눈: 복시, 시야흐림]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 귀 및 부속기관: 귀울림]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 피부 및 피하조직: 안면부종, 피부질환]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[- 검사: 혈중크레아티닌증가, 체중증가]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[이 중 시판 전 임상시험에서 나타나지 않았던 예상하지 못한 약물유해반응은 경련악화 0.10%(4명/3,926명, 4건), 위장장애, 귀울림, 수면장애, 피부질환, BUN증가, 혈변이 각각 0.03%(1명/3,926명, 1건)으로 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[중대한 유해사례가 인과관계와 상관없이 2명에서 3건(대장암종, 위장염, 폐렴) 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="2"><![CDATA[신장애 환자에서 유해사례 발현율이 15.71%(11명/70명, 14건)로 높게 보고되었고, 이 중 이 약과 인과관계를 배제할 수 없는 약물유해반응은 10.00% (7명/70명, 10건)로 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 항뇌전증약을 치료받은 환자는 자살충동 또는 자살행동, 우울증의 발현 또는 악화 및 기분과 행동의 비정상적 변화를 보인다. 11종의 다른 항뇌전증약을 사용하여 199개의 위약-대조 임상 시험(단독요법과 부가요법)을 분석한 결과 항뇌전증약 복용환자는 위약 투여환자와 비교 시 약 2배의 자살충동 또는 자살행동의 위험을 보였다. 12주의 치료기간 동안 자살행동 또는 자살충동 발생율은 27,864명의 항뇌전증약 치료환자에서 0.43%였으며 16,029명의 위약 투여 환자에서는 0.24%였다. 이는 치료받은 530명 환자 중 한 명은 자살 충동 또는 자살 행동을 보인 것을 의미한다. 동 약물 치료 환자에서 4건의 자살이 있었고 위약 치료 환자에서의 자살은 없었다. 그러나, 자살 예수가 너무 적어 이 약과 자살의 연관성을 결론지을 수는 없다. 항뇌전증약 복용에 의한 자살충동 또는 자살행동의 위험증가는 약물치료 시작 초기 1주에 관찰되었고 치료기간 동안 지속되었다. 대부분의 임상시험은 24주 이상을 초과할 수 없었으며 24주를 초과한 자살충동 또는 자살행동의 위험은 평가할 수 없었다. 자살충동 또는 자살행동 위험은 분석된 11종의 항뇌전증약에서 일관적이었다. 다양한 작용기전과 사용범위를 가진 항뇌전증약에서의 위험성 증가는 어떤 효능으로든 사용된 모든 항뇌전증약에 대해서도 위험성이 있음을 나타낸다. 그 위험성은 분석된 임상시험에서 연령(5-100세)에 따라 차이가 나지는 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 국내 자발적 이상사례 보고자료(1989-2014년)를 분석한 결과, 이상사례가 보고된 다른 의약품에서 발생한 이상사례에 비해 통계적으로 유의하게 많이 보고된 이상사례는 다음과 같이 나타났다. 다만, 이로서 곧 해당성분과 다음의 이상사례 간에 인과관계가 입증된 것을 의미하는 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 정신계: 섬망]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 국내 시판 후 이상사례 보고자료(1989-2015년 6월)를 토대로 실마리정보 분석·평가 결과 새로 확인된 이상사례는 다음과 같다. 다만, 이로서 곧 해당성분과 다음의 이상사례 간에 인과관계가 입증된 것을 의미하는 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 신경계: 마비(얼굴마비)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 환자 및 보호자에게 항뇌전증약이 우울증의 징후 및 증상의 발현 또는 악화, 비정상적 기분과 행동의 변화, 자살충동 및 자살행동 또는 자해충동의 위험을 증가시킬 수 있음을 알려 환자에게 이러한 증상 또는 행동이 발현될 경우 즉시 의료전문가에게 보고될 수 있도록 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약의 유효성은 당뇨병성 말초 신경병증 및 대상 포진후 신경통 환자를 대상으로 한 임상시험에서 입증되었다. 다른 신경병증성 통증에 대한 유효성은 평가되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 운전 및 기계 사용에의 영향: 이 약은 어지러움 및 졸음을 유발할 수 있다. 환자들은 이 약이 환자들의 이런 활동에 영향을 주는지에 대해 알기 전까지는 이 약을 복용하는 동안 운전 및 복잡한 기계의 조작 혹은 잠재적인 위험성이 있는 활동을 하지 않도록 권고되어야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4)&nbsp;스티븐스-존슨증후군(SJS) 및 독성표피괴사용해(TEN)를 포함하여 생명을 위협하거나 치명적일 수 있는 중증피부이상반응(SCAR)이 이 약의 치료와 관련하여 국외에서 드물게 보고되었다. 처방 시 환자에게 징후와 증상을 알리고 피부 반응을 면밀히 관찰해야 한다. 이러한 피부 반응을 암시하는 증상 및 징후가 나타나는 경우 이 약을 즉시 중단하고 대안 치료법을 고려해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 프레가발린은 인체에서 거의 대사되지 않으며, 주로 미변화체로 뇨로 배설된다(2%미만의 용량만이 대사체로 뇨에서 재흡수 됨). in vitro에서 약물의 대사를 저해하지 않으며, 혈장 단백질에 결합하지 않아 약동학적 상호작용을 유발하지 않고, 또한 이에 영향을 받지 않는 것으로 보인다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 따라서, in vivo시험에서 프레가발린과 페니토인, 카바마제핀, 발프론산, 라모트리진, 가바펜틴, 로라제팜, 옥시코돈, 에탄올 사이에는 임상적으로 연관성 있는 약동학적 상호작용이 관찰되지 않았다. 모집단에 대한 약동학적 분석에서 경구용 혈당강하제, 이뇨제, 인슐린, 페노바르비탈, 티아가빈 및 토피라메이트는 프레가발린의 클리어런스에 임상적으로 유의적인 영향을 주지 않는 것으로 나타났다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 프레가발린과 노르에치스테론 및/혹은 에치닐 에스트라디올과 같은 경구피임제의 병용투여는 상호간의 항정 상태의 약동학에 영향을 미치지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 대조 임상시험에서, 프레가발린과 옥시코돈, 로라제팜, 에탄올의 다회 병용투여는 호흡에 임상적으로 중요한 영향을 미치지 않았다. 프레가발린은 옥시코돈으로 인해 발생한 인지력 및 운동기능의 감소에 영향을 미친다. 프레가발린은 에탄올 및 로라제팜의 효과를 증강시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 시판 후 조사에서, 약물남용 환자를 포함하여&nbsp;프레가발린과 다른 중추신경계 억제제를 복용한 환자에서 호흡부전, 혼수 및 사망이&nbsp;보고된 바 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 시판 후 조사에서, 아편유사 진통제와 같은 변비 유발 성분의 약물과 병용투여 시, 하부소화기계 기능 감소 (예를 들어, 장폐쇄증, 무력 장폐쇄증, 변비)와 관련된 사례가 보고된 바 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 고령의 지원자에서 약력학적 상호작용에 대한 연구는 행하여지지 않았다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 임부 및 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 임부: 임부를 대상으로 프레가발린을 투여한 적절한 자료는 제한적이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 중 프레가발린 노출에 대한 2,700건 이상을 포함하는 관찰연구자료(덴마크, 핀란드, 노르웨이 및 스웨덴에서 행정 및 의료기록부의 정기적인 수집 데이터)에서 프레가발린 노출에 따른 주요 선천성기형, 부정적인 출생결과 및 출생 후 비정상적인 신경발달 결과의 위험성을 추정하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 주요 선천성기형: 첫 삼분기(임신 초기 3개월 이내)에 항뇌전증약물 비노출군 대비 프레가발린 노출군에 대한 표준 메타분석에서, 보정된 유병률(aPRs) 및 95% 신뢰구간(CI)은 1.13(0.97-1.33)으로 통계적으로 유의한 증가는 관찰되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 출생 결과 : 항뇌전증약물 비노출군 대비 프레가발린 노출군에 대한 표준 메타분석에서, 사산 (aPRs=1.72, 95 % CI 1.02-2.91) 및 임신기간보다 작은 영아(SGA, aPRs=1.21, 95 % CI 1.01-1.44) 항목을 제외하고는 저체중 출생, 조산, 낮은 아프가(Apgar)점수 및 소두증의 위험성은 통계적으로 유의한 증가를 나타내지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[· 출생 후 신경발달 결과 : 항뇌전증약물 비노출군 대비 프레가발린 노출군에 대한 표준 메타분석에서, 주의력 결핍 과잉행동장애(ADHD), 자폐스펙트럼 장애(ASD) 및 지적장애(ID)의 보정된 위험비(aHR)와 95% 신뢰구간(CI)은 각각 1.32(1.04-1.67), 1.00(0.68-1.47), 1.03(0.80-1.32)이었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[일부 유의하게 나타난 결과(사산, SGA, ADHD)는 충분하지 않은 예수와 교란인자 등을 고려하여 신중하게 해석해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[자궁 내에서 프레가발린에 노출된 신생아에게서 신생아 금단 증후군이 보고되었다. 임신 중 가바펜티노이드와 오피오이드에 동시 노출될 경우, 신생아 금단 증후군의 위험이 증가할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[동물을 대상으로 한 시험에서 생식독성이 나타났다. 이 약은 산모에 대한 유익성이 태아에 대한 위험성을 상회하는 경우를 제외하고는 임부에 투여하지 않는다. 가임여성에 투여 시 효과적인 피임법을 실시해야 한다(3. 다음 환자에는 신중히 투여할 것 참조).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 수유부: 프레가발린은 수유부의 모유 중으로 이행된다. 영아에 대한 프레가발린의 안전성은 밝혀진바 없으므로 프레가발린을 투여하는 동안 수유는 권장되지 않는다. 영아에 대한 모유수유의 유익성과 산모에 대한 치료의 유익성을 고려하여 모유수유를 중단할지 또는 프레가발린 투여를 중단할지 결정해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 고령자에 대한 투여 (만 65세 이상)">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[고령자에서 연령 증가에 따라 프레가발린의 클리어런스는 감소하는 경향이 있다. 프레가발린의 경구 클리어런스의 감소는 고령에 따른 크레아티닌 클리어런스의 감소와 연관된다. 연령 증가에 따라 신기능이 저하된 환자에서 이 약의 용량조정이 필요할 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 과량투여시의 처치">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[시판 후 조사에서, 프레가발린의 과량투여시 관찰된 가장 흔한 이상반응은 정동장애, 졸림, 혼돈 상태, 우울증, 동요, 안절부절이었다. 발작도 보고되었다. 프레가발린을 과량 투여 시, 일반적인 보조요법(supportive measures) 및 필요하다면 혈액투석이 필요하다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="10. 보관 및 취급상의 주의사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 어린이의 손이 닿지 않는 곳에 보관한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 다른 용기에 바꾸어 넣는 것은 사고원인이 되거나 품질 유지 면에서 바람직하지 않으므로 이를 주의한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="11. 기타">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 전임상 안전성 자료]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 동물에 대한 약리학적 안전성시험결과 프레가발린은 임상적으로 연관된 용량에서 내약성이 양호한 것으로 나타났다. 랫드 및 원숭이에 대해 실시한 반복투여 독성시험에서 활동감소, 활동증가 및 운동실조와 같은 중추신경계에 대한 영향이 관찰되었다. 임상 최고 추천 용량에서의 인체 평균 노출의 5배 이상에 해당되는 용량에 장기간 노출된 고령의 albino 랫드에서 망막위축 빈도의 증가가 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 프레가발린은 마우스, 랫드, 혹은 토끼에서 태자독성을 유발하지 않았다. 랫드 및 토끼에서의 태자독성은 인체 투여용량보다 상당히 높은 고용량에 노출된 경우에만 나타났다. 출생 전후에 대한 독성시험에서, 프레가발린은 인체 최고 추천용량의 2배 이상의 용량에 노출시킨 랫드의 태자에서 발달독성을 나타내었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 프레가발린은 in vitro 및 in vivo 시험의 결과로 볼 때 유전독성을 나타내지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(4) 프레가발린은 랫드 및 마우스를 대상으로 2년 발암성 시험을 실시하였다. 인체 추천 최고용량인 1일 600mg에서의 평균 인체 노출과 비교하여 24배의 노출에 해당하는 용량에 노출된 랫드에서 종양은 관찰되지 않았다. 또한, 평균 인체 노출용량과 비슷한 용량에 노출된 마우스에서 종양빈도의 증가는 관찰되지 않았다. 그러나 고용량의 노출에서 혈관육종 빈도의 증가가 관찰되었다. 마우스에서 프레가발린으로 유도된 종양형성의 기전은 혈소판 변화 및 내피세포증식과 연관된 비유전적인 기전이었다. 단기간 및 제한된 장기간의 임상자료를 근거로 랫드 및 인체에서는 혈소판 변화가 나타나지 않았다. 따라서, 이것과 연관된 인체에서의 위험성의 증거는 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(5) 어린 (Juvenile) 랫드에서 나타난 독성의 종류는 성인 랫드에서 관찰된 것과 질적으로 다르지 않았으나, 태자 랫드에서 좀 더 예민하였다. 치료용량의 노출에서, 활동증가, 이갈이 및 성장에 대한 약간의 변화(일시적인 체중증가 억제)등의 중추신경계 임상증후의 증거가 있었다. 발정주기에 대한 효과는 인체 치료노출의 5배에서 관찰되었다. 인체 치료 노출의 2배 이상의 용량에 1-2주 동안(청각 놀람 반응)/5주 동안(학습/기억) 노출된 랫드의 태자에서 신경행동/인지에 대한 영향이 관찰되었다. 인체치료노출의 2배 이상의 용량으로 1-2주 동안 노출된 어린 랫드에서 청각놀람반응의 감소가 나타났다. 9주 동안 노출한 후에는 이러한 효과가 더 이상 관찰되지 않았다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 글루코파지

```json
{
  "ITEM_SEQ": "200401015",
  "ITEM_NAME": "글루코파지정500밀리그램(메트포르민염산염)",
  "ENTP_NAME": "(주)유유제약",
  "ITEM_PERMIT_DATE": "20040303",
  "CNSGN_MANUF": null,
  "ETC_OTC_CODE": "전문의약품",
  "CHART": "한면에 M이라는 문자와 다른 면에는 500이라는 숫자가 새겨진 백색 원형의 필름 코팅정이다.",
  "BAR_CODE": "8806445013504,8806445013511,8806445013528,8806445013535,8806445013542,8806535000407,8806535000414,8806535000421",
  "MATERIAL_NAME": "총량 : 이 약 1정 (526.49mg) 중|성분명 : 메트포르민염산염|분량 : 500.00|단위 : 밀리그램|규격 : BP|성분정보 :",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200401015/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200401015/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200401015/NB",
  "INSERT_FILE": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200401015/II",
  "STORAGE_METHOD": "기밀용기, 실온(1~30℃)보관",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "90정(15정/PTPX6), 500정/병",
  "EDI_CODE": "644501350",
  "PERMIT_KIND_NAME": "신고",
  "ENTP_NO": "1300",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20261002",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상주의사항변경(부작용포함), 2026-10-02/사용상의 주의사항, 2023-07-21/사용상주의사항변경(부작용포함), 2018-08-09/사용상주의사항변경(부작용포함), 2018-02-03/용법용량변경, 2018-02-03/사용상주의사항변경(부작용포함), 2016-08-25/용법용량변경, 2016-08-25/제품명칭변경, 2016-08-25/제품명칭변경, 2013-02-04/용법용량변경, 2010-08-12/사용상주의사항변경(부작용포함), 2007-02-05/용법용량변경, 2007-02-05/효능효과변경, 2007-02-05",
  "TOTAL_CONTENT": "이 약 1정 (526.49mg) 중",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M223014]메트포르민염산염",
  "INGR_NAME": "[M051756]포비돈|[M101951]셀라세페이트|[M223556]스테아르산마그네슘|[M234066]프탈산디에틸|[M244405]카르나우바납",
  "ATC_CODE": "A10BA02",
  "ITEM_ENG_NAME": "Glucophage Tab. 500mg (Metformin Hydrochloride)",
  "ENTP_ENG_NAME": "Yuyu Pharma",
  "MAIN_INGR_ENG": "Metformin Hydrochloride",
  "BIZRNO": "1238101790",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 글루코파지 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[식이요법 및 운동요법을 통해 혈당 조절이 충분치 않은 제2형 당뇨병 환자의 치료. (특히, 과체중인 당뇨병 환자)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[ㆍ 성인에서 이 약은 단독요법 또는 다른 경구용 혈당강하제나 인슐린과 병용하여 사용할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[ㆍ 10세이상의 소아 및 성장기 청소년에서 이 약은 단독요법 또는 인슐린과 병용하여 사용할 수 있다]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 글루코파지 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[성인]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[투여 용량은 개인별로 약물효과와 내약성을 근거로 결정되어야 하며, 1일 추천 최대용량을 초과하지 않아야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 위장관계 이상반응을 감소시키고 적절한 혈당조절에 필요한 최소용량을 확인하기 위하여 반드시 저용량으로 투여를 시작해야 하며, 1일 2～3회, 1회 500mg을 식사와 함께 투약한다. 용량의 증가는 매주 500mg씩 점차적으로 증량하며, 2000mg까지 투약할 경우는 보통 1일 2회 아침, 저녁으로 분할하여 투약한다. 2000mg을 초과하는 경우에는 1일 3회로 나누어 식사와 함께 투약하고 1일 최대 2550mg까지 투여할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[투약 개시 및 용량 조절시 이 약에 대한 치료반응을 측정하고 최소 유효용량을 확인하기 위하여 공복 시 혈당을 측정해야 한다. 혈중 당화 혈색소 농도를 약 3개월 간격으로 측정하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약의 치료 목표는 단일요법으로 투여하거나, 설폰요소계 또는 인슐린과 병용투여 시, 최소 유효용량으로 투여하여 공복 시 혈당과 혈중 당화 혈색소 농도를 정상 수준 혹은 정상과 가까운 수준으로 감소시키는 것이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[일반적으로 식사요법만으로 혈당이 조절되던 환자가 일시적으로 혈당이 조절되지 않을 경우, 이 약을 단기간 투여하는 것으로도 충분한 효과를 얻을 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소아 및 성장기 청소년]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이약은 10세 이상의 소아 또는 성장기 청소년에 사용할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[일반적인 개시용량은 1일 1회 500 밀리그람이며 식사 중 또는 식사 종료 후 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[일주일 후에 혈당 수치를 측정하여 용량을 조절해야 한다. 위장관계 부작용은 점진적인 용량 증가로 개선될 수 있다. 1일 최대용량은 2000mg이며. 해당 투여량을 2~3회로 나누어 투약한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[신 장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 stage 3a의 중등도(moderate) 신장애 환자(크레아티닌 청소율[CrCl] 45≤~&lt;60ml/min 또는 사구체 여과율(GFR) 45≤~&lt;60mL/min/1.73㎡) 중, 유산산증 위험을 증가시킬 만 한 다른 증상을 동반하지 않은 경우 다음과 같은 용량 조절에 의해서 사용할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 시작용량은 1일 1회 500mg 또는 850mg을 투여한다. 1일 최대 투여 용량은 1000mg으로, 2회로 분할하여 투여한다. 신기능을 3-6개월 마다 면밀히 관찰해야 한다. 크레아티닌 청소율 또는 사구체 여과율이 45ml/min 또는 45ml/min/1.73㎡ 미만으로 저하될 경우, 이 약의 투여는 즉각 중단되어야 한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 글루코파지 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 경고">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심한 유산산증 또는 저혈당증을 일으킬 수 있다. 유산산증으로 인한 사망 사례가 보고된 바 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에게는 투여하지 말 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 중등도(stage3b) 및 중증의 신장애환자(크레아티닌 청소율&lt;45ml/min 또는 사구체 여과율&lt;45ml/min/1.73m<sup>2</sup>), 탈수, 심각한 감염,심혈관계 허탈(쇽), 급성 심근경색, 패혈증과 같은 신기능에 영향을 줄 수 있는 급성 상태]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 급성 및 불안정형 심부전 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 방사선 요오드 조영물질을 정맥내 투여하는 검사(예 : 정맥요로조영술, 정맥담관조영술, 혈관조영술, 조영제를 사용한 컴퓨터단층촬영술 등)를 받는 환자(급성신부전을 일으킬 수 있고, 이 약을 투여 받는 환자에서는 유산산증과 관련이 있다. 따라서 이러한 검사가 계획된 환자 중 사구체여과율&gt;60ml/min/1.73m<sup>2</sup>인 경우는 적어도 검사 시점 또는 사전에 이 약의 투여를 중단해야 하고, 48시간 이내에는 재투여가 불가능하다. 신기능 재평가 후 추가 손상 위험이 없을 것으로 판명된 이후에만 치료를 재개한다. 중등도 신장애 환자의 경우(사구체여과율 45~ 60ml/min/1.73m<sup>2</sup>), 이 약은 요오드화 조영제 투여 48시간 전 반드시 중단되어야 하며 48시간 이내에는 재투여가 불가능하다. 신기능 재평가 후 추가 손상 위험이 없을 것으로 판명된 이후에만 치료를 재개한다.)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 이 약 또는 비구아니드계 약물에 과민반응의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 제 1형 당뇨병, 유산산증, 혼수를 수반하거나 그렇지 않은 당뇨병케톤산증을 포함하는 급성 또는 만성 대사성산증 환자 및 케톤산증의 병력이 있는 환자[제 1형 당뇨병과 당뇨병케톤산증은 인슐린으로 치료한다.]]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 당뇨병성 전혼수]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 중증감염증 또는 중증 외상성 전신장애 환자에서는 이 약의 치료는 일시적으로 중지되어야 하고 환자의 경구적 섭취가 회복되고 신기능이 정상으로 판명될 때 치료를 다시 시작해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 수술 과정의 경우에(음식과 수액의 섭취에 제한이 없는 가벼운 수술은 제외) 이 약은 수술 48시간 전에 일시적으로 중지되어야 하고, 최소 48시간이 지난 후 신기능이 정상이라고 판명된 후에 치료를 다시 시작해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 영양불량상태, 기아상태, 쇠약상태, 뇌하수체기능부전 또는 부신기능부전 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 간 기능장애(손상된 간 기능은 유산산증의 몇몇 경우와 관련이 있기 때문에, 일반적으로 임상적 또는 실험실적으로 간 질환의 증거가 있는 환자에게는 이 약의 투여를 피해야 한다.), 폐경색, 중증의 폐기능장애 환자 및 기타 저산소혈증을 수반하기 쉬운 상태, 과도한 알코올 섭취자, 탈수증, 설사, 구토 등의 위장장애 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 태반 기능 부전, 자간전증 및 자궁 내 성장지연 위험이 있는 임신부 (7. 임부에 대한 투여항 참조)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 다음 환자에게는 신중히 투여할 것">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(유산산증과 저혈당의 가능성이 있다.).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 불규칙한 식사, 식사 섭취량 부족]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 격렬한 근육운동]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 상호작용이 있는 약물을 투여하는 환자]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 유산산증 : 유산산증은 매우 드물기는 하나 심각하며, 치료기간 중 이 약이 축적되어 나타나는 대사성 합병증이다. 발생한 경우에 있어서는 50%가 치명적이다. 유산산증은 급성신기능악화, 심폐질환 및 패혈증 상태에서 빈번하게 발생한다.&nbsp;유산산증은 조직의 유의한 관류저하와 저산소증이 있을 때, 당뇨병을 포함하는 병리생리학적 상태와 결부되어 나타날 수 있다. 유산산증은 혈중 젖산 농도 증가(5mmol/L 초과), 혈중 pH저하, 음이온 간의 차이 가 늘어나는 전해질 불균형과 젖산/피루브산염의 비가 증가하는 것을 특징으로 한다. 이 약이 유산산증의 원인이라고 여겨지는 경우, 이 약의 혈중농도는 일반적으로 5㎍/mL을 초과하는 것으로 나타난다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약을 투여 받은 환자에 있어서 유산산증의 발현에 대한 보고는 매우 적다(연간 환자 1,000명당 약 0.03건, 치명적인 경우는 연간 환자 1,000명당 약 0.015건). 보고된 경우는 주로 많은 내ㆍ외과적인 문제가 병합된 경우와 많은 약물의 복합투여 등의 상태에서, 내인적 신장질환과 신장 관류저하를 포함하는 신기능이 유의하게 저하된 당뇨병 환자에서 일차적으로 발생된 것이다. 유산산증의 위험은 신기능 저하의 정도와 환자의 나이에 따라 증가된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[덧붙여 이 약은 저산소증, 탈수, 패혈증과 관계된 증상이 나타날 경우 즉각 투여를 중지해야 한다. 간기능이 손상된 경우 젖산 배설능력이 유의적으로 저하될 수 있으므로, 일반적으로 간질환의 임상적 또는 실험실적 소견이 있는 환자의 경우 이 약을 투여하지 않는다. 알코올은 이 약이 젖산대사에 영향을 미치게 할 가능성이 있으므로, 이 약을 투여 받는 동안 급ㆍ만성적인 알코올의 과량섭취는 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[유산산증의 시작은 때때로 구별이 어렵고 권태, 근육통, 호흡곤란, 무력증과 복부 통증과 같은 비특이적 증상들을 수반한다. 산증이 더 심해질 경우 체온저하, 저혈압과 저항성 서맥부정맥이 나타날 수 있다. 환자와 의사는 이러한 증상들의 중요성에 대해 알고 있어야 하며, 환자는 만약 이러한 증상이 나타나는 경우 의사에게 즉시 알려야 한다. 혈청 전해질, 케톤, 혈당, 혈중 pH(&lt;7.35), 젖산농도와 이 약의 혈중 농도도 유산산증을 확인하는데 유용할 수 있다. 또한, 유산산증의 의심이 큰 경우에는 젖산의 측정결과를 기대할 것 없이 필요한 처치를 한다. 특히, 투여 개시 초기 투여량을 증가한 경우에는 유산산증이 발생하기 쉬우므로 주의한다. 치료 초기에 환자가 이 약의 특정 용량에서 안정화되면 흔히 위장관 증상이 나타날 수 있으나, 후기에 나타나는 위장관 증상은 유산산증이나 다른 심각한 질병 때문일 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약을 투여 받은 환자의 공복 시 정맥 혈장의 젖산 농도가 정상상한치 이상이지만 5mmol/L이하인 경우, 유산산증이 임박했다는 것을 나타내지 않으며, 잘 조절되지 않은 당뇨병이나 비만, 지나친 육체활동 또는 검체를 다루는데 있어 기술적인 문제와 같은 다른 기전에 기인할 수 있다. 유산산증은 케톤산증(케톤뇨증과 케톤혈증)의 증거가 없는 대사성 산증이 나타나는 당뇨환자에서 의심해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[유산산증은 입원치료를 요하는 내과적 응급상황이다. 이 약을 투여한 환자에서 유산산증이 일어난 경우, 약물을 즉시 투여 중지하고 즉각 일반적인 보조요법을 실시해야 한다. 이 약은 투석이 가능하기 때문에(양호한 혈역학적 조건에서 170mL/분에 이르는 청소율), 산증을 정상화하고 축적된 약물을 제거하기 위해 즉각적인 혈액 투석이 추천된다. 이러한 처치는 때때로 즉각적인 증상 호전과 회복을 가져온다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 소화기계 : 위장관계 증상(설사, 구역, 구토, 복부팽만, 식욕부진, 소화불량, 변비, 복통)은 이 약 투여 시 나타나는 가장 일반적인 반응이며, 특히 치료의 초기에는 위약 투여군에 비해 이 약 단독 투여 군에서 약 30% 정도 빈번하게 발생한다. 이러한 증상은 일반적으로 일시적이며, 치료를 계속하는 동안 자연적으로 사라진다. 때때로, 일시적인 용량감소가 유용할 수 있다. 임상 시험에서는 약 4%의 환자가 위장관계 반응으로 이 약을 중지하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[치료초기 동안 위장관계 증상은 용량과 관련하여 발생되기 때문에 용량을 점차적으로 증가시키거나, 이 약을 식사와 함께 투여함으로써 감소시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[심각한 설사 그리고/또는 구토는 탈수와 신전 질소혈증을 일으킬 수 있으므로, 이런 조건하에서는 일시적으로 중지하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약에 안정화가 이루어진 환자의 경우, 비특이적인 위장관계 증상은 치료에 기인한 것이 아니라 병발한 질병이나 유산산증의 가능성이 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 감각기계 : 치료초기 동안, 약 3%의 환자가 불쾌하거나 금속성 미각을 호소하나, 보통 점차 소실된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 피부 : 발진 등이 나타날 수 있으므로 이러한 경우 투여를 중단한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 혈액계 : 드물게 빈혈, 백혈구 감소, 혈소판 감소가 나타날 수 있다. 흔하게 비타민 B12 결핍이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 간장 : 때때로 간기능 이상이 나타날 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 저혈당 : 드물게 중증의 지연성 저혈당을 일으킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 소아에서의 이상반응 : 소규모 소아 코호트인 10~16세 연령의 환자에 1년동안 메트포르민을 투여한 임상시험 뿐만 아니라 발표된 그리고 시판 후 조사결과에서 보고된 이상반응은 그 특성 및 심각도 측면에서 성인에서 보고된 이상반응과 유사했다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 신기능에 대한 모니터링 : 이 약은 대부분 신장으로 배설되고, 이 약의 축적과 유산산증의 위험은 신기능의 장애 정도에 따라 증가된다. 이 약은 치료 시작 전과 그 후 정기적으로 사구체 여과율을 평가해야 한다. 신기능이 정상인 환자는 적어도 1년에 1회는 신기능 검사를 확인하여야 한다. 정상치보다 낮은 크레아티닌 청소율의 환자 및 고령자는 적어도 1년에 2~ 4회는 신기능 검사를 확인하여야 한다. 크레아티닌 청소율이 &lt;45ml/min (사구체여과율 &lt;45ml/min/ 1.73m<sup>2</sup>)인 경우, 이 약 투여를 중지한다. 탈수증상(심각하거나 지속적인 구토 또는 설사)이 있거나 신기 능에 영향을 주는 약물투여를 시작하는 경우 (고혈압 치료제 또는 이뇨제 및 비스테로이드성 소염진통제(NSAIDs) 와 같은) 등 급격한 신기능 손상을 초래할 수 있는 상황에서는 특별한 주의가 필요하다. 이러한 급성 상황에서는 즉시 그리고 일시적으로 메트포르민 투여를 중단해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 당뇨병 유사증상 : 당뇨병의 진단이 확립된 환자에 대하여만 적용을 고려한다. 당뇨병 이외에도 내당능 이상, 요당양성 등 당뇨병 유사증상(신성 당뇨, 노인성 당대사 이상, 갑상선 기능 이상 등)을 가진 질환이 있는 것에 유의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 투여 중의 조절 : 투여 중에 투여가 필요 없게 된 경우나, 감량이 필요한 경우 또는 환자의 악화, 감염증의 합병 등에 의해 효과가 없게 되거나 불충분하게 된 경우가 있으므로, 식사 섭취량, 체중변화의 추이, 혈당치, 감염증의 유무 등에 유의하여 투여 지속의 여부, 투여량, 약제의 선택 등에 유의한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 저산소증 상태 : 어떤 원인에 의한 심혈관계 허탈(쇽), 급성 울혈성심부전, 급성 심근경색과 저산소증으로 특징지을 수 있는 다른 조건은 유산산증과 연관되어 있으며 신전 질소혈증을 일으킬 수 있다. 이 약의 치료를 받는 환자에서 이러한 일이 일어난다면, 이 약의 투여를 즉시 중지해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 심기능 : 심부전 환자의 경우 저산소증 및 신기능 저하의 위험이 더 높다. 안정형 만성 심부전 환자의 경우, 메트포르민은 정기적인 심장 및 신장기능 모니터링을 통해 투여할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 알코올 섭취 : 알코올은 젖산 대사에 대해 이 약이 미치는 영향을 증대시킨다고 알려져 있다. 따라서 이 약을 투여하는 동안 급성 또는 만성적인 알코올의 과량섭취는 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 비타민 B<sub>12</sub>치 : 혈청 비타민 B<sub>12</sub> 수치를 매년 모니터링하는 것을 권고한다. 낮은 비타민 B<sub>12</sub> 수치의 위험은 메트포르민 용량, 치료 기간 증가 및/또는 비타민 B<sub>12</sub> 결핍을 유발하는 것으로 알려진 위험 인자가 있는 환자에서 증가한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 조절되던 당뇨환자의 변화 : 전에 이 약으로 제 2형 당뇨병이 잘 조절되었던 환자에서 실험실적 비정상 소견이나 임상적 질환(특히 모호하며 잘 정의되지 않는 질환)이 발현되면 즉시 케톤산증이나 유산산증의 발현에 대해 평가해야 한다. 혈청 전해질, 케톤, 혈당에 대해 검사하고, 필요하다면 혈중 pH, 젖산, 피루브산염과 이 약의 농도에 대해서도 검사한다. 만약 어떠한 형태라도 산증이 나타났다면, 이 약의 투여를 즉시 중지하고, 다른 적절하고 올바른 조치를 취한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 저혈당 : 저혈당은 일반적인 사용 환경 하에서 이 약을 단독 투여한 환자에서는 나타나지 않으나, 열량 섭취가 불충분한 경우, 격렬한 운동이 열량 섭취로 보충되지 못한 경우나 다른 혈당강하제(설폰요소, 인슐린 등) 또는 알코올을 병용 투여하는 경우에 발생한다. 특히, 고령자, 쇠약하거나 영양 불균형인 환자, 부신이나 뇌하수체 부전 환자 또는 알코올 중독자인 경우 저혈당이 나타나기 쉽다. 저혈당은 고령자, β-아드레날린 차단 약물을 투여하는 사람에서는 식별하기 어려울 수 있다. 이 약의 투여에 의해 저혈당 증상이 인정되는 경우에는 일반적으로 설탕(자당)을 투여하며, α-글루코시다제 저해제(아카보즈, 보글리보스)와의 병용에 의해 저혈당 증상이 인정되는 경우에는 포도당을 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 혈당조절의 실패 : 어떤 당뇨 치료법으로 안정화된 환자가 발열, 경련, 감염 또는 수술과 같은 스트레스에 노출되면 일시적으로 혈당조절에 실패할 수 있다. 이러한 시기에는 이 약을 투여 중지하고, 일시적인 인슐린 투여가 요구될 수 있다. 이 약은 급성 위기 상태가 소실된 후 투여를 재개할 수 있다. 일정 수준으로 혈당을 저하시키는 경구혈당강하제의 효과는 많은 환자에게 있어 일정 기간 후에는 저하된다. 질환의 진행이나 약물에 대한 반응 감소 때문에 일어나는 이러한 현상은 2차 실패로 알려져 있고, 초기 치료 기간동안 약물이 효과가 없는 1차 실패와는 구별된다. 이 약과 설폰요소 요법으로 2차적 실패가 되었다면, 인슐린 요법을 시작하는 것이 필요할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 특정 직업의 환자 : 드물게 심한 유산산증, 중증의 지연성 저혈당을 일으킬 수 있으므로 고소작업, 자동차 운전 등에 종사하고 있는 환자에 투여할 경우에는 주의한다. 또한, 유산산증 및 저혈당에 대한 주의에 대하여 환자 및 그 가족에게 충분하고 철저하게 주의시킨다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 환자들에게 이 약과 다른 치료방법의 잠재적 유익성과 위험성에 대해 알려야 한다. 또한, 식사요법의 지속, 규칙적인 운동 계획, 정기적인 혈당검사, 당화 혈색소, 신기능과 혈액학적 수치에 대한 검사의 중요성에 대해 알려야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[유산산증의 위험, 그것의 증상과 발현될 수 있는 소인에 대해 환자에게 설명하여야 한다. 만약 설명할 수 없는 과호흡증, 근육통, 피로, 비정상적인 의식혼미, 또는 다른 불특정적인 증상이 나타나면, 즉시 이 약을 중지하고 의료진에게 알리도록 하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[환자에게 이 약을 투여하는 동안 급성이든 만성이든 과다한 알코올 섭취의 위험에 대해 조언해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약과 경구용 설폰요소와 병용 시 저혈당을 일으킬 수 있지만, 이 약 단독으로는 보통 급성 저혈당을 일으키지 않는다. 병용요법의 초기에 저혈당의 위험, 증상과 치료, 그리고 발현될 수 있는 조건에 대해 환자에게 설명하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[13) 경구혈당강하제의 투여는 식사 단독 요법이나 식사와 인슐린의 병용 치료와 비교하여 심혈관계 사망률의 증가와 관련 있다고 보고 된 바 있다. 이러한 경고는 제 2형 당뇨병인 환자에서 혈당 저하 약물이 혈관계 합병증을 예방하거나 지연시키는 효과를 평가하기 위해 University Group Diabetes Program(UGDP)에서 수행된 연구에 기초한다. 5～8년 동안 식사요법과 규정된 양의 톨부타미드(1.5g/day) 또는 식사요법과 규정된 용량의 펜폴민(100mg/day)을 투여받은 환자는 심혈관계 사망률이 식사요법만을 실시한 환자의 약 2.5배라고 UGDP는 보고하였으며, 이 두 투여군의 투여중지라는 결과를 가져왔다. 이러한 결과 해석에 대한 반대 의견이 있음에도 불구하고, UGDP 연구의 결과는 이러한 경고에 대한 합당한 기초를 제공한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[환자에게 이 약과 다른 형태의 치료의 잠재적 유익성과 위험성에 대해 주지시켜야 한다. 이 연구에서는 설폰요소계 중 하나의 약물(톨부타미드)과 비구아니드계 중 하나(펜폴민)만이 포함되어 있지만, 각 계열의 약물 중 작용기전과 화학적 구조의 유사성이라는 측면에서, 이러한 경고를 관련된 다른 혈당강하제에도 적용할 수 있다는 점을 고려하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[14) 모든 당뇨 치료의 반응은, 정상적인 범위로 수치를 강하시킬 목적으로 공복 시 혈당과 당화 혈색소 수치를 정기적으로 측정하여 모니터링 해야 한다. 용량 결정 초기에는 공복 시 혈당을 치료 반응을 결정하는데 사용할 수 있다. 따라서 혈당과 당화 혈색소 모두 모니터링 되어야 한다. 당화 혈색소치는 장기간 조절을 평가하는데 특히 유용하다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[15) 초기와 정기적인 혈액학적 수치(예를 들어 헤모글로빈/헤마토크릿, 적혈구지수)와 신기능(혈청 크레아티닌)의 모니터링은 최소 1년을 기준으로 행해져야 한다. 이 약으로 치료 중 거대적혈모구성 빈혈이 드물게 관찰되며, 의심 된다면 비타민 B<sub>12 </sub>결핍 가능성을 확인해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[16) 소아 및 성장기 청소년]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[메트포르민의 투여를 시작하기에 앞서 환자가 2형 당뇨병인지에 대해 확인해야 한다. 1년간 지속된 대조 임상시험에서 메트포르민이 성장 및 성적 성숙에 영향을 주지 않는 것으로 밝혀졌으나 이러한 특정 포인트에 대한 장기 시험결과는 없다. 따라서 소아, 특히 사춘기 이전의 소아를 이 약으로 치료할 때 이러한 파라미터에 미치는 메트포르민의 영향을 주의 깊게 관찰할 것을 권장한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10~12세 연령의 소아]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[소아 및 성장기 청소년에 대한 대조 임상시험에 단 15명의 10~12세 연령의 소아가 참여했다. 비록 12세 이하의 소아에서 메트포르민의 유효성 및 안전성은 12세 이상의 소아에서의 유효성 및 안전성과 차이가 없었으나 10~12세 연령의 소아에 메트포르민을 처방할 때 특별히 주의를 기울일 것을 권장한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 다음 약제와 병용에 의해 혈당강하 작용이 증강 또는 감약될 수 있으므로 병용하는 경우에는 혈당치 및 다른 환자의 상태를 충분히 관찰하면서 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 혈당강하 작용을 증강시키는 약제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[인슐린제제, 설폰아미드계 및 설폰요소계 약제, α-글루코시다제 저해제, 단백동화스테로이드, 구아네티딘, 살리실산염(아스피린 등), β-차단제(프로프라놀롤 등), MAO 저해제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 혈당강하 작용을 감약시키는 약제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[에피네프린, 교감신경약, 코르티코스테로이드, 갑상선호르몬, 난포호르몬, 에스트로겐, 경구용 피임약, 치아짓과 기타 이뇨제, 피라진아미드, 이소니아짓, 니코틴산, 페노치아진계 약제, 페니토인, 칼슘채널 길항제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 알코올: 특히 다음과 같은 환경에서 급성 알코올 중독기에 유산산증의 위험성이 증가된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 공복 또는 영양실조]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- 간장애]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[음주 및 알코올이 포함되어 있는 약물의 복용을 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 요오드 표지 조영제: 신부전은 요오드가 표지된 조영제를 정맥 투여하는 것과 연관되어 발생할 수 있으며 이로 인해 메트포르민의 축적을 유발할 수 있으며 유산산증의 위험성에 환자를 노출시킬 가능성이 있다. 요오드 표지 조영제를 이용한 검사를 시작하기 전 또는 시작할 때 메트포르민의 투여를 중단해야 하며 최소 48시간 후에 그리고 신기능 재평가 후 추가 손상 위험이 없을 것으로 판명된 이후에만 치료를 다시 시작해야 한다. (2.다음 환자에게는 투여하지 말 것. 참조)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 글리부라이드 : 제 2형 당뇨병인 환자에 대한 단회투여 연구에서 이 약과 글리부라이드의 병용 투여는 이 약의 약물 동력학적 또는 약물 동태학적 특성에 변화를 일으키지 않았다. 글리부라이드의 AUC와 Cmax가 감소하는 것이 관찰되었으나, 편차가 크다. 이 연구에서 단회투여와 이 약의 혈중 농도와 약물 동태학적 효과간의 상관관계가 없는 것은 이런 상호 작용의 임상적 유의성이 불명확하다는 것을 나타낸다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 푸로세미드 : 건강한 사람에서 단회투여로 이 약과 푸로세미드의 약물상호작용에 대한 연구는, 병용투여에 의해 각 물질의 약물동력학적 수치들이 영향을 받는다는 것을 나타냈다. 푸로세미드는 이 약의 신장 청소율의 유의적인 변화 없이 이 약의 혈장농도를 증가시키며, 혈중 Cmax를 22%, 혈중 AUC를 15% 상승시킨다. 이 약과 함께 투여했을 때, 단일 투여에 비해 푸로세미드의 Cmax와 AUC가 각각 31%와 12% 감소되었으며, 푸로세미드의 신장 청소율의 변화 없이 최종 반감기를 32% 감소시킨다. 만성적으로 이 약과 푸로세미드를 병용투여 하였을 때 상호작용에 관한 유용한 정보는 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 니페디핀 : 정상인 건강한 지원자에서 단회투여로 이 약과 니페디핀의 약물상호작용에 대한 연구는, 니페디핀과의 병용 투여가 혈장 내 이 약의 Cmax와 AUC를 각각 20%와 9% 증가시키며, 요중 배설을 증가시킨다. Tmax와 반감기는 영향이 없다. 니페디핀은 이 약의 흡수를 촉진시킨다. 이 약은 니페디핀에 영향을 크게 미치지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 신기능에 영향을 미칠 수 있거나 유의한 혈역학적 변화를 야기하거나 신세뇨관 분비로서 배설되는 양이온 약물과 같이 이 약에 영향을 미칠 수 있는 약물 : 메트포르민은 유기양이온수송체(Organic Cation transporter, OCT) OCT1, OCT2의 기질이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- OCT1 억제제(베라파밀 등)와 병용 시 메트포르민의 약효가 저하될수 있음]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- OCT1 유도제(리팜피신 등)와 병용 시 메트포르민의 위장관 흡수 및약효가 증가될 수 있음]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- OCT2 억제제(시메티딘, 돌루테그라비르, 라놀라진, 트리메토프림, 반데타닙, 이사부코나졸 등)와 병용 시 메트포르민의 신배설을 감소시킬수 있어 메트포르민의 혈중 농도가 상승할 수 있음]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[- OCT2, OCT1 동시 억제제(크리조티닙, 올라파립)와 병용 시 메트포르 민의 신배설 및 약효에 영향을 줄 수 있음]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[따라서 메트포르민과 이러한 약물을 병용 투여 할 경우 메트포르민의 혈중 농도가 상승할 수 있으므로, 이 점에 대하여 특히 신장애 환자의 경우 주의가 필요하다. OCT 억제제/유도제는 메트포르민의 약효를 변화시킬 수 있으므로 필요한 경우 메트포르민의 용량 조절을 고려할 수있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[또한, 선택적 COX-II(Cyclo-oxygenase) 억제제를 포함한 비스테로이드성 소염진통제(NSAIDs), 안지오텐신전환효소 억제제(ACE inhibitors), 안지오텐신 II 수용체 길항제(angiotensin II receptor antagonists), 이뇨제 (특히 루프 이뇨제) 등은 신기능에 불리한 영향을 줄 수 있어 유산산증의 위험을 증가시킬 수 있으므로, 메트포르민과 병용 투여 할 경우 신기능을 면밀하게 관찰해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 기타 : 건강한 지원자에 대한 단회 병용 투여 연구에서, 이 약과 프로프라놀롤, 이 약과 이부프로펜의 약물동력학적 성질은 서로 영향을 받지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약이 혈장 단백질과 결합하는 것은 무시해도 좋을 정도이므로, 혈장 단백질과 광범위하게 결합하는 설폰요소와 비교할 때, 살리실산, 설폰아미드, 클로람페니콜과 프로베네시드와 같이 단백질과 다량 결합하는 약물과는 상호작용이 적다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 임부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 전후기(periconceptional phase)와 임신 중 조절되지 않은 고혈당은 선천성 이상, 유산, 임신으로 인한 고혈압, 자간전증 및 주산기 사망률 증가의 위험과 관련이 있다. 임신 중 고혈당과 관련된 위험을 줄이기 위해 임신 기간 동안 혈당 수치를 가능한 한 정상에 가깝게 유지하는 것이 중요하다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[메트포르민은 태반을 통과하며 태반 통과 수준은 모체에서의 농도만큼 높을 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신전후기(periconceptional phase) 및 임신 중 메트포르민 사용에 대한 다양한 연구(임상연구, 레지스터 기반 코호트 연구, 메타 분석 등)로부터 확인된 데이터(1000건 이상의 노출 결과)에 따르면, 임신 전후기(periconceptional phase) 및/또는임신 중 메트포르민 노출로 인한 선천성 이상 및/또는 태아/신생아 독성 위험 증가는 확인되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[자궁 내 메트포르민에 노출된 출생아는 재태 연령에 비해 작을 수 있다. 출생아의 장기적 체중 결과에 및 대사합병증에 미치는 메트포르민의 영향에 대한 증거는 제한적이다. 최대 4세까지의 운동-사회성 발달에는 영향을 미치지 않는 것으로 보이나, 4세 이후에 대한 결과는 제한적이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[임신 예정이거나 임신 중 혈당조절을 목적으로 임상적으로 필요한 경우 인슐린에 추가 또는 대안으로서 메트포르민의 사용을 고려할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[그러나, 태반 기능 부전, 자간전증, 자궁 내 성장지연의 위험도가 있는 임부의 경우 메트포르민으로 치료를 시작하지 않는다. 출생 체중 감소를 방지하기 위해 태아 발달을 면밀히 모니터링 해야 하며, 만약 태아의 성장 지연이 확인되면 메트포르민의 투여를 중단한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 모유로 분비되며 이 약에 대한 신생아/유아에서의 이상반응은 보고되지 않았다. 그러나 보고된 연구결과가 제한적이므로, 이 약으로 치료 중 수유는 권장되지 않는다. 수유의 유익성, 수유부에 대한 약물의 중요성 및 유아에서의 이상반응의 잠재적 위험성을 고려하여, 수유를 중단할 것인지 약물 치료를 중단할 것인지 결정하여야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 소아에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1년 동안 10-16세인 소아 당뇨병 환자에 대한 대조 임상시험에서는 성인에서 보여지는 것과 유사한 혈당조절 효과를 보였다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="10. 고령자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[고령자에 있어 노화는 신기능 저하와 관련이 있기 때문에 환자의 신기 능에 근거하여 적절한 혈당 조절 효과를 얻는 최소용량을 설정해야 한다. 고령자는 정기적으로 신기능을 모니터링 해야 하고, 일반적으로 고령자에게는 이 약의 최대용량을 투여하지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="11. 과량투여시의 처치">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약을 85g까지 투여하여도, 이러한 상태에서 유산산증이 일어나더라도 저혈당이 유발되지는 않는다. 이 약은 양호한 혈역학적 조건에서 170mL/분에 이르는 청소율로 투석된다. 따라서 이 약의 과량투여가 의심되는 환자에서 축적된 약물을 제거하기 위해 혈액 투석은 유용할 수 있다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="12. 기타">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약은 1차적 또는 2차적으로 재생성되는 약물이나 탐닉으로 야기시키는 약물동태학적 성질을 나타내지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 장기간 발암성시험이 랫트(용량 104주 지속)와 마우스(91주 지속)에 대해 각각 900mg/Kg/day와 1500mg/Kg/day의 용량으로 실시되었다. 이러한 용량은 체표면적에 기초한 인체의 1일 최대 허용량의 약 3배이다. 암ㆍ수 마우스 모두에서 이 약과 관련된 발암성의 증거는 없었다. 유사하게 수컷 랫트에서 이 약에 의한 종양 유발가능성은 없었다. 그러나 900mg/Kg/day로 투여한 암컷 랫트에서 양성 간질성 자궁 용종이 증가하는 것이 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[복귀돌연변이시험(S. typhimurim), 유전자 돌연변이시험(마우스 림프종 세포), 염색체 이상시험(인 림프구) 또는 생체 내 소핵 시험(마우스 골수세포)에서 이 약의 변이원성 가능성에 대한 증거는 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[암ㆍ수 랫트의 수태능은 600mg/Kg/day의 고용량, 또는 체표면적을 기준으로 최대 허용량의 약 2배를 투여했을 때 이 약에 의해 영향을 받지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 이 약을 삼키기 어려운 환자의 경우, 복용시 분할선을 이용하여 이등분한 후 복용한다.(글루코파지정1000밀리그램에 한함.)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 체중에 대한 영향 : 일반적으로 사용되는 다른 혈당강하제(설포닐우레아계, 치아졸린디온계 등)와 비교할 때, 이 약은 제2형 당뇨병 환자의 치료 시 체중 증가를 일으키지 않아 유익하다. 체중을 유지하거나 감소시켜 체중 증가와 관련된 다른 위험 요소들을 제한한다. 장기간 사용 시 보다 안정적인 혈당 조절 및 당뇨병 합병증의 위험을 감소시킨다. 성인과 소아에 대한 임상시험에서 이 약은 체중증가 없이 혹은 약간의 체중 감소와 함께 혈당 조절을 개선시켰다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 미토콘드리아 질환이 알려진 또는 의심되는 환자: 질환을 악화시킬 수 있는 젖산 산증 악화 및 신경학적 합병증의 위험으로 인해 젖산 산증 및 뇌졸중-유사 삽화를 동반한 미토콘드리아성 뇌병증(멜라스, MELAS) 증후군 및 모계 유전성 당뇨병 및 난청(MIDD)과 같은 미토콘드리아 질환이 있는 환자에게 메트포르민 투여가 권장되지 않는다. 메트포르민 복용 후 멜라스 증후군 또는 모계 유전성 당뇨병 및 난청을 시사하는 징후 및 증상이 있는 경우, 이 약의 투여를 즉시 중단하고 신속한 진단 평가를 시행해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="13. 보관 및 취급상의 주의사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 어린이의 손이 닿지 않는 곳에 보관한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 다른 용기에 바꾸어 넣는 것은 사고원인이 되거나 품질유지면에서 바람직하지 않으므로 이를 주의한다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

## 리피토

```json
{
  "ITEM_SEQ": "200410090",
  "ITEM_NAME": "리피토정10밀리그램(아토르바스타틴칼슘삼수화물)",
  "ENTP_NAME": "비아트리스코리아(주)",
  "ITEM_PERMIT_DATE": "20041125",
  "CNSGN_MANUF": "Viatris Pharmaceuticals LLC, Pfizer Manufacturing Deutschland GmbH",
  "ETC_OTC_CODE": "전문의약품",
  "CHART": "흰색의 원형 필름코팅정",
  "BAR_CODE": "8800734003405,8800734003412,8800734003429,8806489002502,8806489002519,8806489002526,8806489002533,8806489002540",
  "MATERIAL_NAME": "총량 : 1정 (103.00 mg) 중|성분명 : 아토르바스타틴칼슘삼수화물|분량 : 10.85|단위 : 밀리그램|규격 : EP|성분정보 : 아토르바스타틴으로서 10 mg",
  "EE_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200410090/EE",
  "UD_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200410090/UD",
  "NB_DOC_ID": "HTTPS://NEDRUG.MFDS.GO.KR/PBP/CMN/PDFDOWNLOAD/200410090/NB",
  "INSERT_FILE": "",
  "STORAGE_METHOD": "기밀용기, 실온보관",
  "VALID_TERM": "제조일로부터 36 개월",
  "REEXAM_TARGET": null,
  "REEXAM_DATE": null,
  "PACK_UNIT": "28정(7정/블리스터X4), 90정/병",
  "EDI_CODE": "073400340",
  "PERMIT_KIND_NAME": "허가",
  "ENTP_NO": "933",
  "MAKE_MATERIAL_FLAG": "완제의약품",
  "NEWDRUG_CLASS_NAME": "",
  "INDUTY_TYPE": "의약품 및 의약외품 수입업",
  "CANCEL_DATE": null,
  "CANCEL_NAME": "정상",
  "CHANGE_DATE": "20260303",
  "NARCOTIC_KIND_CODE": null,
  "GBN_NAME": "사용상주의사항변경(부작용포함), 2026-03-03/사용상주의사항변경(부작용포함), 2025-04-08/사용상주의사항변경(부작용포함), 2025-02-11/사용상주의사항변경(부작용포함), 2023-07-08/사용상의 주의사항, 2021-07-12/사용상주의사항변경(부작용포함), 2020-11-17/사용상주의사항변경(부작용포함), 2019-10-18/사용상주의사항변경(부작용포함), 2019-08-05/사용상주의사항변경(부작용포함), 2018-08-27/사용상주의사항변경(부작용포함), 2018-07-14/사용상주의사항변경(부작용포함), 2017-06-24/사용상주의사항변경(부작용포함), 2016-06-02/사용상주의사항변경(부작용포함), 2015-08-28/사용상주의사항변경(부작용포함), 2015-02-12/사용상주의사항변경(부작용포함), 2013-10-25/제품명칭변경, 2013-10-25/사용상주의사항변경(부작용포함), 2013-06-06/사용상주의사항변경(부작용포함), 2013-01-29/용법용량변경, 2013-01-29/효능효과변경, 2013-01-29/제품명칭변경, 2013-01-25/성상변경, 2012-09-12/사용상주의사항변경(부작용포함), 2010-02-11/사용상주의사항변경(부작용포함), 2010-01-22/사용상주의사항변경(부작용포함), 2010-01-07/사용상주의사항변경(부작용포함), 2009-11-07/사용상주의사항변경(부작용포함), 2008-06-27/사용상주의사항변경(부작용포함), 2007-09-24/용법용량변경, 2007-09-20/효능효과변경, 2007-09-20/효능효과변경, 2006-11-07/용법용량변경, 2006-11-07/사용상주의사항변경(부작용포함), 2006-08-03/사용상주의사항변경(부작용포함), 2006-04-26/효능효과변경, 2006-04-26/저장방법 및 유효기간(사용기간)변경, 2005-12-29/사용상주의사항변경(부작용포함), 2005-05-16/용법용량변경, 2005-05-16/효능효과변경, 2005-05-16/효능효과변경, 2005-03-23",
  "TOTAL_CONTENT": "1정 (103.00 mg) 중",
  "EE_DOC_DATA": "(아래 원문: 효능효과)",
  "UD_DOC_DATA": "(아래 원문: 용법용량)",
  "NB_DOC_DATA": "(아래 원문: 사용상의주의사항)",
  "PN_DOC_DATA": null,
  "MAIN_ITEM_INGR": "[M215219]아토르바스타틴칼슘삼수화물",
  "INGR_NAME": "[M040826]히드록시프로필셀룰로오스|[M051564]탄산칼슘|[M060073]미결정셀룰로오스|[M099033]크로스카르멜로스나트륨|[M214655]폴리소르베이트 80|[M223367]유당수화물|[M223556]스테아르산마그네슘|[M239373]시메티콘 유제|[M255386]오파드라이흰색(YS-1-7040)",
  "ATC_CODE": "C10AA05",
  "ITEM_ENG_NAME": "Lipitor Tab. 10mg",
  "ENTP_ENG_NAME": "Viatris",
  "MAIN_INGR_ENG": "Atorvastatin Calcium Trihydrate",
  "BIZRNO": "3158601434",
  "RARE_DRUG_YN": "N",
  "DATA_PROTECT_START_DATE": null,
  "DATA_PROTECT_END_DATE": null
}
```

### 리피토 · 효능효과 `EE_DOC_DATA`

```xml
<DOC title="효능효과" type="EE">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1. 다음의 심장혈관 질환에 대한 위험성감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 관상동맥 심장 질환에 대한 임상적 증거는 없으나, 관상동맥 심장 질환의 다중위험요소(55세 이상, 흡연, 고혈압, 낮은 HDL-콜레스테롤치 또는 조기 관상동맥 심장 질환의 가족력 등)가 있는 성인 환자의]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 심근경색증에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 뇌졸중에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 혈관재생술 및 만성 안정형 협심증에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 관상동맥 심장 질환에 대한 임상적 증거는 없으나, 관상동맥 심질환의 다중위험요소(망막병증, 알부민뇨, 흡연, 또는 고혈압 등)가 있는 제2형 당뇨병 환자의]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 심근경색증에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 뇌졸중에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 관상동맥 심장 질환에 대한 임상적 증거가 있는 성인 환자의]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(1) 비치명적 심근경색증에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(2) 치명적 및 비치명적 뇌졸중에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(3) 혈관재생술에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(4) 울혈심부전으로 인한 입원에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[(5) 협심증에 대한 위험성 감소]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2. 고지혈증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 원발성 고콜레스테롤혈증(이형접합 가족형 및 비가족형) 및 혼합형 이상지질혈증(Fredrickson Type Ⅱa 및 Ⅱb형) 환자의 상승된 총 콜레스테롤, LDL-콜레스테롤, 아포-B 단백, 트리글리세라이드 수치를 감소시키고 HDL-콜레스테롤치를 증가시키는 식이요법의 보조제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 식이요법에 적절히 반응을 하지 않는 원발성 이상베타리포프로테인혈증(Fredrickson Type III)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 혈청 트리글리세라이드가 상승된 환자(Fredrickson Type IV)의 식이요법보조제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 동형접합 가족형 고콜레스테롤혈증 환자의 총 콜레스테롤, LDL-콜레스테롤치를 감소시키기 위해 다른 지질저하제(예, LDL-apheresis)와 병용하거나, 다른 지질저하제로의 치료가 불가능한 경우]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3. 식이요법에도 불구하고 여전히 아래의 기준에 해당되는 이형접합 가족형 고콜레스테롤혈증을 가진 10 ～ 17세의 소아환자(여성의 경우 초경 이후의 환자)의 총콜레스테롤, LDL-콜레스테롤, 아포-B 단백 수치를 감소시키는 식이요법의 보조제]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[가. LDL-콜레스테롤이 여전히 190 mg/dL 이상 (≥ 190 mg/dL) 이거나]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[나. LDL-콜레스테롤이 여전히 160 mg/dL 이상(≥160 mg/dL) 이고, 조기 심장혈관 질환의 가족력이 있는 경우 또는 해당 소아환자에서 두 가지 이상의 다른 심장혈관 질환의 위험인자가 있는 경우]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 리피토 · 용법용량 `UD_DOC_DATA`

```xml
<DOC title="용법용량" type="UD">
  <SECTION title="">
    <ARTICLE title="">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아토르바스타틴을 투여전 및 투여중인 환자는 표준 콜레스테롤 저하식을 하여야 하며, 하루 중 아무 때나 음식물과 상관없이 투약할 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1. 고지혈증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[권장 초회 용량은 1일 1회 아트로바스타틴으로서 10 mg이나, 더 많은 LDL-콜레스테롤치 감소가 요구되는 환자의 경우 1일 1회 20 mg 또는 40 mg(45 % 이상의 LDL-콜레스테롤치 감소가 요구되는 경우에 한함.)으로 시작할 수 있다. 이 약은 1일 1회 10 ～ 80 mg의 용량범위로 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약의 초회용량 및 유지용량은 치료목표 및 반응 등을 고려하여 환자의 특성에 따라 개별화되어야 하며, 투여시작 및/혹은 용량적정 후, 2 ～ 4주안에 지질수치들을 분석하고, 이에 따라 용량을 조정해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[치료의 목표는 LDL-콜레스테롤치를 저하시키는 것이므로, 치료의 시작 및 치료반응 평가시 LDL-콜레스테롤치를 이용하는 것을 권장한다. 다만, LDL-콜레스테롤 수치를 이용할 수 없는 경우에는 치료반응을 모니터링하기 위해 총 콜레스테롤 수치를 사용한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[동형접합 가족형 고콜레스테롤혈증 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약의 투여용량은 1일 1회 10 ～ 80 mg으로, 다른 지질저하 치료법(예, LDL apheresis)과 병행하거나, 이런 지질저하 치료법이 불가능한 경우에 이 약을 투여한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2. 이형접합 가족형 고콜레스테롤혈증 소아환자(10 ～ 17세)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[권장 초회용량은 이 약으로서 1일 10 mg이며, 권장 최대용량은 1일 20 mg이다(소아 환자군에서 이 약 20 mg보다 고용량을 투여한 임상자료는 없다.). 투여용량은 개개의 환자에서 권장되는 치료목표에 따라 적절히 증감한다. 용량은 4주 또는 그 이상의 간격을 두고 조절하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[○ 신장애 환자 :]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[신장질환은 아토르바스타틴의 혈장농도나 LDL-콜레스테롤 저하효과에 영향을 미치지 않으므로 용량을 조절할 필요가 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[○ 고령자 :]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[70세 이상의 고령 환자군에 대한 유효성과 안전성은 보통 성인 환자군의 경우와 유사하다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```

### 리피토 · 사용상의주의사항 `NB_DOC_DATA`

```xml
<DOC title="사용상의주의사항" type="NB">
  <SECTION title="">
    <ARTICLE title="1. 경고">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[현저한 크레아틴키나아제(CK) 레벨 상승이 나타나거나 근육병증으로 진단되거나 의심되는 경우 아토르바스타틴 치료를 중단해야 한다. 또한 급성 및 심각하게 여겨지는 근육병증 또는 횡문근융해에서 이차적으로 신부전으로 발전할 수 있는 위험요소(예, 중증 급성감염, 저혈압, 주요 외과수술, 외상, 중증 대사, 내분비, 전해질 장애 및 제어되지 않는 간질)를 갖는 환자는 아토르바스타틴 치료를 일시적으로 보류 또는 중단해야 한다(‘5. 일반적 주의','근육병증/횡문근융해’ 참조).]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="2. 다음 환자에는 투여하지 말 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약 및 이 약의 구성성분에 과민반응 환자(아나필락시스, 혈관신경 부종, 다형홍반, 스티븐스-존슨 증후군, 독성표피괴사용해)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 활동성 간질환 환자 또는 혈청 아미노전달효소치의 상승이 정상상한치의 3배 이상 상승된 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 근질환 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 임부 또는 임신하고 있을 가능성이 있는 여성 및 수유부]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 10세 미만의 소아]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 글레카프레비르 및 피브렌타스비르를 투여 중인 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 이 약은 유당을 함유하고 있으므로, 갈락토오스 불내성(galactose intolerance), Lapp 유당분해효소 결핍증(Lapp lactase deficiency) 또는 포도당-갈락토오스 흡수장애(glucose-galactose malabsorption) 등의 유전적인 문제가 있는 환자에게는 투여하면 안 된다.(유당함유 제제에 한함)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 급성 간 부전 또는 비대상성 간경화 환자]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="3. 다음 환자에는 신중히 투여할 것.">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 알코올 중독자 또는 간질환의 병력이 있는 환자(‘ 4. 이상반응’항 참조)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 다음과 같은 횡문근융해에 대한 소인이 있는 환자에 대해서는 투여를 시작하기 전에 CK 수준을 측정하여 신중히 투여해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 신기능 손상 또는 신장애 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 갑상샘기능저하증 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 유전성 근육이상의 개인병력 또는 가족력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(4) 스타틴계열이나 피브레이트(fibrate)계열 사용시 근육 독성의 병력이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(5) 간질환의 병력 또는 상당량의 알코올을 섭취하는 경우]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(6) 70세를 초과하는 고령자로 횡문근융해의 소인이 있는 환자]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 중증 근육 무력증 또는 안근 무력증 환자(같은 종류 또는 다른 종류의 스타틴계 약물을 투여했을 때 재발한 사례가 보고되었다.)]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="4. 이상반응">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 아토르바스타틴은 일반적으로 내약성이 좋다. 이상반응은 대체로 경미하고 일시적이었다. 이 약과 연관된 이상반응으로 인하여 임상시험 중 투여를 중단한 사례는 2 % 미만의 환자에서 발생하였다. 아토르바스타틴에 대한 위약 대조 임상시험에서 16,066명의 환자(이 약 투여군 8,755명 대 위약 투여군 7,311명)가 중앙값 53주의 기간 동안 약물을 투여 받았으며, 위약 투여군의 4.0 %와 아토르바스타틴 투여군의 5.2 %에서 이상반응으로 인해 투여를 중단하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 임상시험 및 시판후 조사에 기초하여 이 약의 이상반응은 다음과 같다. 이상반응에 대한 발현빈도는 다음과 같다. ; 매우 자주(≥ 1/10), 자주(≥ 1/100, &lt;1/10), 때때로(≥ 1/1,000, &lt;1/100), 드물게(≥ 1/10,000, &lt;1/1,000), 매우 드물게(&lt;1/10,000)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 전신 : 때때로 무력감, 권태감, 가슴통증, 말초부종, 피로, 발열]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 감염 : 자주 코인두염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 대사계 : 자주 고혈당증, 때때로 저혈당증, 체중증가, 식욕부진]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(4) 소화기계 : 자주 변비, 복부팽만감, 소화불량, 구역, 설사, 때때로 복통, 구토, 트림, 췌장염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(5) 호흡기계 : 자주 인두·후두 통증, 코피]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(6) 정신계 : 때때로 불면증, 악몽]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(7) 신경계 : 자주 두통, 때때로 어지러움, 지각이상, 감각저하, 미각이상, 기억상실, 드물게 말초신경병증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(8) 근골격계 및 결합조직 : 자주 근육통, 관절통, 사지통, 근·골격계 통증, 근육경련, 관절종창, 등통증, 때때로 목통증, 근육피로, 파열에 의한 합병증, 드물게 근육병증, 근육염, 횡문근융해, 힘줄장애, 근육파열, 매우 드물게 루푸스양 증후군, 빈도불명-면역매개성 괴사성 근육병증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(9) 혈액 및 림프계 : 드물게 혈소판감소증]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(10) 혈관계: 혈관염]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(11) 면역계 : 자주 알레르기 반응, 매우 드물게 아나필락시스]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(12) 간ㆍ담도계 : 때때로 간염, 드물게 담즙정체, 매우 드물게 간부전]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(13) 눈 : 때때로 시야흐림, 드물게 시각장애]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(14) 귀 : 때때로 이명, 매우 드물게 청력소실]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(15) 피부 및 피하조직 : 때때로 두드러기, 피부발진, 가려움, 탈모, 혈관부종, 드물게 혈관신경성 부종, 다형홍반을 포함한 물집피부염, 피부점막안증후군(스티븐슨-존슨 증후군), 독성표피괴사용해(리엘증후군), 태선 모양 약물 반응]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(16) 생식기계 : 매우 드물게 여성형 유방]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(17) 검사 : 자주 간기능 검사이상, 혈중 CK 증가, 때때로 요중 백혈구 양성]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 아토르바스타틴 위약대조 임상연구 중 다음과 같은 추가 이상반응이 나타났다. 아래에 기술된 모든 이상반응이 아토르바스타틴과 인과관계가 있는 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 정신계 : 악몽]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 눈 : 시야 흐림]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 귀 : 이명]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(4) 소화기계 : 구토, 복부 이상, 간염, 췌장염, 담즙울체, 담즙울체성황달, 간기능 검사치이상(혈청 ALT 수치의 상승), 위장염, 장염, 입안건조, 직장출혈, 식도염, 트림, 설염, 구강궤양, 구내염, 담낭통, 구순염, 위ㆍ십이지장궤양, 연하곤란, 흑색변, 치은출혈, 이급후중(배설 뒤 남는 통증)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(5) 호흡기계 : 기관지염, 비염, 폐렴, 호흡곤란, 천식, 코피]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(6) 신경계 : 감각이상(지각이상), 말초신경병증, 현기증, 광민감반응, 졸음, 건망증, 비정상꿈, 성욕감소, 감정불안증, 운동협조실조, 사경, 안면마비, 과운동증, 우울증, 긴장항진]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(7) 근골격계 및 결합조직 : 근육경련, 근육피로, 근염, 근질환, 관절염, 점액낭염, 건활막염, 근무력증, 목의 통증, 건구축, CK 상승, 혈중 미오글로빈상승]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(8) 피부 및 피하조직 : 가려움, 발진, 탈모증, 접촉성피부염, 피부건조, 발한, 여드름, 두드러기, 습진, 지루, 피부궤양]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(9) 비뇨생식기계 : 발기불능, 요로감염, 빈뇨, 방광염, 혈뇨, 배뇨곤란, 신장결석, 야간뇨, 부고환염, 유방섬유낭, 질출혈, 알부민뇨, 유방비대, 자궁경부 분비물, 신장염, 요실금, 요저류, 급박뇨, 비정상 사정, 자궁출혈, 착색뇨]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(10) 대사 및 영양장애 : 저혈당증, 고혈당증, 식욕부진, 식욕증진]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(11) 전신이상 및 투여부위 이상 : 권태감, 맥관신경성 부종, 흉통, 협심증, 안면부종, 열, 경부강직, 전신부종]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(12) 특수감각 : 약시, 이명, 안구건조, 굴절이상, 안출혈, 청각상실, 녹내장, 착후각, 미각상실, 미각도착]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(13) 혈액 및 림프계 : 혈소판감소증, 백혈구감소, 빈혈]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(14) 내분비계 : 테스토스테론 저하, 코린에스테라제 상승, TSH 상승, ACTH 상승, 알도스테론 저하, 여성형 유방]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(15) 신장 : 칼륨상승, BUN상승]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(16) 기타 : 뇌경색, 심계항진, 빈맥]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(17) 검사 : 소변 중 백혈구 양성]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 소아환자 (10세 ～ 17세)(아토르바스타틴정제 10, 20 mg에 해당)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이형접합 가족형 고지혈증을 가진 10 ～ 17세 소아환자를 대상으로 한 6개월 동안의 임상시험에서 나타난 이상반응 프로파일은 일반적으로 위약군에서 나타난 것과 유사하였다. 약물과의 인과관계와 상관없이 양쪽 그룹 모두에서 가장 흔하게 나타난 이상반응은 감염이었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 혈장 CK 수치(정상범위의 3배 이상)의 증가를 보인 경우는 임상연구에서 다른 HMG-CoA 환원효소 억제제의 경우 3.1 % 발생한데 비하여 아토르바스타틴은 2.5 % 발생하였다. 정상치 상한범위의 10배 이상의 수치를 보인 경우는 아토르바스타틴 투여 환자 중 0.4 %에서 나타났다. 이 환자 중 0.1 %는 근육통, 민감성(tenderness) 또는 쇠약증 등을 보였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 국내에서 시판후 6년동안 실시한 사용성적 조사결과는 다음과 같다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 일반사용성적조사 : 11,535명을 대상으로 실시한 시판후 조사결과 이상반응의 발현빈도율은 인과관계와 상관없이 1.78 %(205례/11,535례)로 보고되었다. 이중 시판전 임상시험에서 나타나지 않았던 새로운 이상반응으로 과중성지방혈증 7례, 안면홍조 4례, 비단백질소증가, 고요산혈증이 각각 3례, 치은비후 1례가 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 장기사용성적조사 : 12주 이상 이 약을 복용한 2,625명을 대상으로 실시한 시판후 장기조사결과 이상반응의 발현빈도율은 인과관계와 상관없이 3.70 %(97례/2,625례)로 보고되었다. 이중 시판전 임상시험에서 나타나지 않았던 새로운 이상반응으로 고요산혈증 7례, 안면홍조, 저체온증, 비단백질소증가가 각각 1례씩 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 일부 스타틴계열 약물과 관련하여 다음과 같은 이상반응이 보고된 바 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 정신신경계 : 수면장애(불면 및 악몽 포함), 기억상실, 우울]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 호흡기계 : 특히 장기투여시 간질성 폐질환과 같은 예외적 사례]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 비뇨생식기계 : 성적 기능이상]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(4) 내분비계 : 당뇨병 : 빈도는 위험인자 존재여부에 따라 다르다. (공복혈당 5.6~6.9 mmol/L, BMI&gt;30kg/m2, 중성지방수치 상승, 고혈압)]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(5) 스타틴 사용과 관련하여 시판 후 인지장애가 드물게 보고되었다. (예, 기억력감퇴, 건망증, 기억상실증, 기억장애, 혼동) 이러한 인지장애는 모든 스타틴 계열 약물에서 보고되었다. 이러한 보고들은 일반적으로 심각하지 않고 약물 사용중단 후 가역적이며, 증상발생 시점(1일~수 년) 및 증상개선(중간값이 3주)은 편차가 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(6) 스타틴계 약물 투여와 관련하여 중증 근육 무력증 또는 안근 무력증의 유발 또는 악화가 보고되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 국내 자발적 유해사례 보고자료(1989-2013년)를 분석한 결과, 유해사례가 보고된 다른 의약품에서 발생한 유해사례에 비해 통계적으로 유의하게 많이 보고된 유해사례는 다음과 같이 나타났다. 다만, 이로서 곧 해당성분과 다음의 유해사례 간에 인과관계가 입증된 것을 의미하는 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[&#x2981; AST증가]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="5. 일반적 주의">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 성별 : 여성의 경우 아토르바스타틴의 농도는(Cmax는 약 20 % 높고 AUC는 약 10 % 더 낮음) 남성과 차이가 있다. 이러한 차이점은 임상적 유의성이 없었으며 남성과 여성간에 지질에 대한 효과는 임상적으로 별 차이가 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 신부전 : 신장질환은 아토르바스타틴의 혈장농도 혹은 LDL-콜레스테롤 저하효과 에 영향을 미치지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 간부전 : 아토르바스타틴의 혈장농도는 만성 알콜성간질환(Child-Pugh Class B) 환자의 경우 현저하게(Cmax가 약 16배, AUC가 약11배) 증가하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 간염 : 이 약의 투여 후 전격성 간염 등의 간염이 나타날 수 있으므로 구역, 구토, 권태감 등의 증상이 발생하는 경우에는 투여를 중지하고 의사에게 알려야한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 가임여성 : 이 약을 투여 받는 가임여성은 이 약물을 투여받는 동안 적절한 피임법을 사용해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 간질성 폐질환 : 일부 스타틴계열 약물과 관련하여 특히 장기 투여시 간질성 폐질환과 같은 이례적인 사례가 보고된 바 있다. 발현되는 양상으로는 호흡곤란, 비생산성 기침 및 일반적인 건강의 악화(피로, 체중감소 및 발열)가 포함될 수 있다. 환자가 간질성 폐질환으로의 발전이 의심될 경우에는 스타틴 약물 치료를 중단하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 근육병증/횡문근융해 : 미오글로빈뇨에 이차적으로 급성 신부전을 동반하는 횡문근융해가 이 약 및 이 계열의 다른 약물에서 드물게 보고되었다. 신기능 부전에 대한 병력은 횡문근융해 발현의 위험인자가 될 수 있다. 이런 환자들은 골격근 효과에 대한 면밀한 모니터링이 도움이 될 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[다른 스타틴과 마찬가지로 아토르바스타틴은 때때로 CK가 정상상한치의 10배 이상 증가와 결합된 근육통증 또는 근육약화로 정의되는 근육병증이 나타날 수 있다. 시클로스포린 및 강력한 CYP3A4 저해제(예, 클래리트로마이신, 이트라코나졸 및 HIV프로테아제 억제제)와 같은 특정한 약물과 아토르바스타틴의 고용량 병용은 근육병증/횡문근융해의 위험을 증가시킨다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[동일한 스타틴 또는 다른 스타틴을 투여했을 때 재발 사례를 포함하여 스타틴 사용과 관련된 자가면역 근육병증인 면역매개성괴사성근육병증이 드물게 보고되었다. 면역매개성괴사성근육병증은 근위근 약화 및 혈중 CK의 증가가 나타나며 스타틴 투여 중지 이후에도 그 증상이 지속된다. 면역매개성괴사성근육병증이 의심될 경우 이 약의 투여를 중단해야 한다. 또한 근육생검에서 유의한 감염을 동반하지 않는 괴사성 근육병증을 보이며 면역억제제 투여 시 증상이 개선된다.&nbsp;또한 항 HMG CoA 환원효소 항체 양성이고, 근육생검에서 유의한 감염을 동반하지 않는 괴사성 근육병증을 보이며 면역억제제 투여 시 증상이 개선된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[근육통 확산, 근긴장, 근육허약 그리고/또는 현저한 CK 상승이 있는 환자는 근육병증을 고려해야 한다. 특히 무기력 혹은 열을 동반한 설명되지 않는 근육통, 근긴장, 근육허약이 나타나는 환자는 즉시 보고하도록 환자에게 교육하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 계열에서 약물치료 동안 근육병증의 위험은 시클로스포린, 피브릭산 유도체, 에리트로마이신, 클래리트로마이신, 엘바스비르, 그라조프레비르, 텔라프레비르, 보세프레비르, HIV 프로테아제 억제제 병용요법 (사퀴나비르와 리토나비르, 로피나비르와 리토나비르, 티프라나비르와 리토나비르, 다루나비르와 리토나비르, 포삼프레나비르, 포삼프레나비르와 리토나비르 포함), 니코틴산, 아졸계 항진균제와 병용투여 시 증가된다 (6'. 상호작용'항 참조). 피브릭산유도체, C형 간염 바이러스 억제제(다클라타스비르, 아수나프레비르, 레디파스비르/소포스부비르 등), 레테르모비르,&nbsp;혹은 지질변화용량의 니코틴산과 아토르바스타틴의 병용투여를 고려하는 의사는 치료상의 유익성이 위험성을 상회하는지를 주의깊게 고려하여야 하고, 근육통증, 근긴장 또는 근육허약(특히, 투여초기 1달 및 두 가지 약물 중 한 약물의 용량증량을 위한 적정기간)과 관련된 증상 및 증후를 주의깊게 모니터링해야 하며 아토르바스타틴의 저용량의 시작용량 및 유지용량의 감소가 고려되어야 한다. 아토르바스타틴과 퓨시드산(경구제)은 병용투여하지 않는다. 주기적인 CK치 측정이 고려되어야 하지만, 모니터링이 심각한 근육병증의 발생을 막는다는 확신은 없다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[횡문근융해를 포함한 근육병증의 사례가 이 약과 콜키신과의 병용투여에서 보고되었고, 이 약과 콜키신과 같이 처방 시 주의가 요구된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[답토마이신과 HMG-CoA 환원효소 억제제를 병용투여하였을 때 근육병증 및/또는 횡문근융해가 보고되었다. 답토마이신 및 HMG-CoA 환원효소 억제제 각각 단독 투여 시 근육병증 및/또는 횡문근융해가 발생할 수 있으므로 병용 투여 시 주의를 기울여야 한다. 답토마이신을 투여 중인 환자에서 일시적으로 이 약의 투여를 중단하는 것을 고려해야 한다]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 간기능 이상 : 다른 지질저하 치료제외 마찬가지로 스타틴은 간기능의 생화학적 이상과 연관되어 있다. 임상시험에서 혈청 아미노전달효소치의 계속적인 증가[정상상한치(ULN)의 3배 이상 증가가 2번이상 나타남]가 아토르바스타틴 투여 환자의 0.7 %에서 나타났다(10 mg투여군 0.2 %, 20 mg투여군 0.2 %, 40 mg투여군 0.6 %, 80 mg투여군 2.3 %).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약 투여 후 간기능 이상, 황달, 전격성 간염, 간염 등의 이상반응이 나타날 수 있으므로 정기적으로 검사를 실시하는 등 충분히 관찰하여 이상이 인정되는 경우에는 투여를 중지하고 적절한 처치를 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[치료 시작 전 간기능 검사를 해야 하며, 그 이후 임상적으로 간손상의 증후를 보이는 환자의 경우 간기능 검사를 반복하여 실시하여야 한다. 시판후조사에서 스타틴을 투여하는 환자에서 치명적 그리고 비-치명적 간부전이 드물게 보고되었다. 이 약으로 치료하는 동안 임상적 증상과 함께 중증 간손상 그리고/또는 고빌리루빈혈증 또는 황달이 나타나는 경우, 즉시 치료를 중단한다. 대체 병인이 발견되지 않는다면 이 약을 다시 투여하지 않아야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아토르바스타틴은 알코올남용자(과다복용자) 또는 간질환의 병력이 있는 사람의 경우 신중하게 투여하여야 한다. 활동성 간질환 환자 또는 설명되지 않는 혈청트랜스 아미나제치의 상승이 지속되는 환자에는 아토르바스타틴을 투여하지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 내분비 기능 : 이 약을 포함한 HMC-CoA 환원효소 저해제에서 HbA1c 및 공복 혈청 당 레벨의 증가가 보고되었다. 그러나, 스타틴제제의 투여로 인한 혈관위험의 감소의 유익성이 고혈당의 위험성을 상회한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 출혈성 뇌졸중 : 관상동맥 심질환의 병력은 없으나 최근 6개월내 뇌졸중이나 일과성 허혈발작을 경험했던 4,731명의 환자를 대상으로 아토르바스타틴 80 mg을 시작용량으로 투여한 임상시험에 대한 하나의 임상시험 후 분석(post - hoc analysis)에서, 위약군과 비교하여 아토르바스타틴 80 mg 투여군에서 출혈성 뇌졸중의 발현이 높다는 보고가 있었다(아토르바스타틴 투여군 55명 대 위약군 33명). 이는 임상시험 시작 당시 이미 출혈성 뇌졸중이 있던 환자군에서 그 위험성이 높아진 것으로 보여진다(아토르바스타틴 투여군 7명 대 위약 투여군 2명). 그러나 아토르바스타틴 80 mg 투여 환자에서 전체 뇌졸중(265명 대 311명) 발생 빈도와 관상동맥 심질환의 발병(123명 대 204명)은 위약군 보다 더 적게 나타났다.&nbsp;최근 출혈성 뇌졸중을 겪은 환자의 이 약 80 mg 사용의 위험성/유익성을 고려할 것]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) CK치 측정 : CK는 격심한 운동 후 또는 CK치를 증가시키는 다른 요인이 존재하는 경우 측정해서는 안된다. CK치가 기저치에서 현저히 상승한 경우, 이 레벨은 5 ～ 7일 안에 결과를 확인하기 위해 재측정해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 이 약 치료 중 특히 권태감 또는 발열을 동반한 근육통증, 압통 또는 근육약화가 생기면 즉시 의사에게 알리도록 해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약 투여 중 이러한 증상이 나타날 경우 CK 레벨을 측정해야 한다. 이 레벨이 현저히 상승한 경우[정상상한치(ULN)의 5배 초과] 치료는 중단되어야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[근육증상이 중증이고 매일 불편한 경우, CK 레벨이 정상상한치 5배 이하라도 치료 중단을 고려해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[증상이 해소되고 CK 레벨이 정상으로 돌아온 경우, 면밀한 모니터링을 하면서 이 약의 재투여 또는 다른 대체 스타틴 도입을 고려해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[이 약은 임상적으로 CK 레벨의 현저한 상승이 나타난 경우 또는 횡문근융해가 진단되거나 의심될 경우 중단해야한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[13) 피부점막안증후군(스티븐슨-존슨 증후군), 독성표피괴사용해(리엘증후군), 다형홍반 : 피부점막안증후군(스티븐슨-존슨 증후군), 독성표피괴사용해(리엘증후군), 다형홍반 등의 수포성 발진이 나타났다는 보고가 있다. 이러한 증상이 나타나는 경우 투여를 중단한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[14) 당뇨병 : 향후 당뇨병이 발생할 위험성이 높은 몇몇 환자들에게서 적절한 당뇨병 치료를 요하는 과혈당증을 유발할 수 있다는 몇 가지 증거가 제시되었다. 그러나 스타틴 제제의 혈관성 위험성 감소효과는 이러한 위험성을 상회하므로 스타틴 치료 중단의 사유가 될 수 없다. 위험성이 있는 환자(공복혈당 5.6~6.9 mmol/L, BMI&gt;30kg/m2, 중성지방수치 상승, 고혈압)들은 진료지침에 따라 임상적 및 실험실적 수치 모니터링을 실시해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[15) 드물게 스타틴계 약물이 중증 근육 무력증 또는 안근 무력증을 유발하거나 악화시킬 수 있다. 이 약은 이러한 상태의 환자에게 주의해서 사용해야 한다. 중증 근육 무력증 또는 안근 무력증이 유발되거나 악화된 경우 투여를 중단해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="6. 상호작용">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 강력한 CYP3A4 억제제 : 이 약은 CYP3A4에 의하여 대사된다. 강력한 CYP3A4 억제제와 이 약의 병용은 아토르바스타틴의 혈장 농도를 증가시킬 수 있다. 상호작용 범위와 효과의 증강은 CYP3A4에 변동성 효과에 의존한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 에리트로마이신, 클래리트로마이신 : 건강인의 경우 아토르바스타틴과 CYP3A4 억제제로 알려진 에리트로마이신(1일 4회 500 mg) 또는 클래리트로마이신(1일 2회, 1일 500 mg)과 병용시 아토르바스타틴 혈장농도가 증가하였다. 그러므로 클래리트로마이신을 투여하는 환자에서 이 약 20 mg 이상을 투여하는 경우 주의해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 프로테아제 억제제와의 병용: 아토르바스타틴 AUC는 이 약 단독투여와 비교하여 간염C 프로테아제 억제제 텔라프레비르와 마찬가지로 몇몇 HIV 프로테아제 억제제와 이 약의 병용 투여로 현저하게 증가되었다. 그러므로 HIV 프로테아제 억제제 티프라노비르와 리토나비르 병용요법 또는 간염C 프로테아제 억제제 텔라프레비르를 투여하는 환자에게 이 약의 병용 은 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[HIV 프로테아제 억제제 로피나비르와 리토나비르 병용 요법으로 투여하는 환자에게 이 약을 처방할 때 주의하여야 하고 가장 낮은 용량을 사용해야 한다. HIV 프로테아제 억제제 사퀴나비르와 리토나비르 병용요법, 다루나비르와 리토나비르 병용요법, 포삼프레나비르, 또는 포삼프레나비르와 리토나비르를 병용요법으로 투여받는 환자에는, 이 약 용량이 20 mg을 넘어서는 안되며 주의하여 사용해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[넬피나비르를 투여받는 HIV 환자에서, 이 약의 치료는 40 mg을 제한되고, 이 약의 필요 최소 용량이 적용될 수 있게 적절한 임상평가가 권장된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[보세프레비르 800 mg, 1일 3회를 7일간 투여하고 6일째 이 약 40 mg, 1일 1회를 병용투여시 이 약의 AUC와 C<sub>max</sub>가 증가하였다(AUC 비율 2.3, C<sub>max</sub> 비율 2.7). 보세프레비르를 투여받는 환자는 이 약 용량이 1일 40 mg를 초과해서는 안 된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 이트라코나졸 : 아토르바스타틴 AUC는 이트라코나졸 200 mg과 이 약 40 mg 병용 투여로 현저하게 증가되었다. 그러므로 이트라코나졸을 투여받는 환자에서 이 약 20 mg 이상을 투여하는 경우 주의해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(4) 다사부비르와 병용하거나 병용하지 않은 옴비타스비르/파리타프레비르/리토나비르: 리토나비르는 강력한 CYP3A 억제제이고, 파리타프레비르, 리토나비르, 다사부비르는 BCRP 억제제이고, 파리타프레비르는 OATP1B1 억제제이므로 다사부비르와 병용하거나 병용하지 않은 옴비타스비르/파리타프레비르/리토나비르를 이 약과 병용 시 아토르바스타틴의 노출을 증가시킬 수 있으므로 병용해서는 안된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약을 CYP3A4 억제제(시클로스포린, 마크로라이드계 항생제 및 아졸계 항진균제)와 투여할 경우 이 약의 혈장농도가 증가할 수 있으므로 신중하게 투여하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[3) 리팜피신 또는 다른 CYP3A4 유도제 : 이 약을 CYP3A4 유도제와 병용 투여시(예. 에파비렌즈, 리팜피신) 아토르바스타틴의 혈중 농도를 감소시킬 수 있다. 리팜피신의 이중 상호작용의 기전 때문에(CYP3A4 유도 및 hepatocyte uptake transporter OATP1B1 억제), 아토르바스타틴과 리팜피신을 병용 투여하는 경우 동시에 투여하는 것이 권장되며, 리팜피신 투여 후 아토르바스타틴을 늦게 투여하면 아토르바스타틴의 혈중 농도가 유의하게 감소한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[4) 이 약과 혈압강하제 또는 혈당강하제 또는 에스트로겐 대체요법을 병용한 임상연구에서 임상적으로 유의할 만한 상호작용은 관찰되지 않았다. 아직 모든 특이한 제제와의 상호작용에 대해 연구된 것은 아니다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[5) 약물수송체&nbsp;억제제 : 아토르바스타틴과 그 대사체는 OATP1B1간-수송체의 기질이다. 또한, 아토르바스타틴은 유출수송체인 P-글리코프로테인(P-gp)의 기질이다. OATP1B1수송체 및 P-gp의 억제제(예, 시클로스포린)와 병용투여시, 아토르바스타틴의 생체이용률을 증가시켜, 근육병증과 같은&nbsp;이상반응의 위험성을 증가시킬 수 있다. 아토르바스타틴 10 mg과 시클로스포린 5.2 mg/kg/day의 병용투여는 아토르바스타틴의 AUC를 8.7배 노출을 증가시켰다(AUC 비율: 8.7).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아토르바스타틴을 시클로스포린과 병용투여시 아토르바스타틴의 투여용량은 10 mg을 초과해서는 안된다. 글레카프레비르 및 피브렌타스비르는 OATP1B1, OATP1B3, P-gp 및 BCRP의 억제제이므로, 아토르바스타틴의 노출을 증가시킨다. 이 약과 병용해서는 안된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1일 아토르바스타틴 20 mg과 레테르모비르 480 mg의 병용투여는 아토르바스타틴의 노출을 증가시켰다(AUC 비율: 3.29). 레테르모비르는 유출수송체 P-gp, BCRP, MRP2, OAT2 및 간수송체 OATP1B1/1B3를 억제하여, 아토르바스타틴의 노출을 증가시킨다. 아토르바스타틴 투여용량은 1일 20 mg을 초과해서는 안된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[병용투여 약물에 따른 CYP3A-및 OATP1B1/1B3-매개 약물상호작용정도는 레테르모비르와 시클로스포린의 병용투여와 다를 수 있다. 레테르모비르와 시클로스포린을 병용투여하는 환자에 아토르바스타틴의 사용은 금기이다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[유방암 내성 단백질(BCRP) 억제제: BCRP 억제제(예, 엘바스비르, 그라조프레비르)와 병용 투여 시 아토르바스타틴의 혈장 농도가 증가하여근육병증의 위험이 증가할 수 있으므로, 필요한 최소용량을 주의하여 사용한다. 아토르바스타틴을 엘바스비르 및 그라조프레비르와 병용 투여하는 경우 아토르바스타틴의 혈장 농도가 1.9배까지 증가한다. 따라서 엘바스비르 또는 그라조프레비르 함유제제를 이 약과 함께 투여받는 환자의 경우, 아토르바스타틴의 용량은 1일 20 mg을 초과해서는 안된다(5.일반적 주의’항 참조).]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[6) 디곡신 : 아토르바스타틴 10 mg과 디곡신을 수회용량 병용시 항정상태의 혈장 디곡신의 농도는 영향을 받지 않는다. 그러나, 80 mg아토르바스타틴을 디곡신과 수회용량 병용 투여 후 항정상태의 혈장 디곡신의 AUC가 증가하였다(AUC 비율: 1.15). 디곡신 투여 환자의 경우 적절히 모니터링하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[7) 경구피임제 : 노르에티스테론 및 에티닐에스트라디올을 함유하는 경구피임제와 이 약의 병용투여시 노르에티스테론 및 에티닐에스트라디올의 AUC가 증가하였다(각각 AUC 비율: 1.28 및 AUC 비율: 1.19). 따라서, 아토르바스타틴을 투여받는 여성이 경구피임제 선택시 이 사항을 고려하여야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[8) 콜레스티폴 : 콜레스티폴과 병용투여시 아토르바스타틴의 혈장농도가 낮아졌다(농도비율: 0.74). 그러나 이 약물들을 단독으로 투여하는 경우보다 아토르바스타틴과 콜레스티폴을 병용투여하는 경우 LDL-콜레스테롤 저하효과는 증가하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[9) 제산제 : 이 약과 마그네슘 그리고 수산화알루미늄을 함유하는 경구용 제산제(antacid) 현탁액과 병용투여시 아토르바스타틴의 AUC가 감소하였다(AUC 비율: 0.66). 그러나, LDL-콜레스테롤의 감소에는 영향이 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[10) 와르파린 : 아토르바스타틴과 와르파린과의 상호작용에 관한 연구가 진행되었다. 그러나 임상적으로 유의적인 상호작용은 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[11) 안티피린 : 이 약과 안티피린의 수회 용량 병용투여는 안티피린의 청소율에 거의 영향을 미치지 않으므로 같은 CYP-450 동종효소를 경유하여 대사되는 약제들과의 상호작용은 기대되지 않는다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[12) 시메티딘 : 시메티딘과 이 약의 상호작용연구에서 상호작용은 확인되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[13) 아지트로마이신 : 아토르바스타틴(1일 1회 10 mg)과 아지트로마이신(1일 1회 500 mg)의 병용투여는 아토르바스타틴의 혈장농도에 영향을 주지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[14) 암로디핀 : 건강한 지원자에 대한 약물-약물 상호작용시험에서 아토르바스타틴80 mg과 암로디핀 10 mg 병용투여시 아토르바스타틴의 AUC가 증가하였으나(AUC 비율: 1.18), 임상적으로 의미있는 결과는 아니었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[15) 테르페나딘 : 아토르바스타틴과 테르페나딘의 병용투여시 테르페나딘의 약물동태에 임상적으로 유의적인 영향이 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[16) 딜티아젬 : 아토르바스타틴(40 mg)과 딜티아젬(240 mg)을 병용 투여시 아토르바스타틴 의 혈중 농도가 더 높게 나타났다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[17) 자몽주스 : 자몽주스는 하나이상의 CYP3A4를 억제하는 성분을 함유하고 있으며, 이는 자몽쥬스 섭취량이 지나칠 경우(하루 1.2 L이상) 아토르바스타틴의 혈중 농도를 증가시킬 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[18) 퓨시드산(경구제): 비록 아토르바스타틴과 퓨시드산과의 약물상호작용에 대한 시험은 실시되지 않았지만, 이 두 약물을 병용투여한 시판 후 경험에서 횡문근융해와 같은 중증의 근육이상이 보고되었다. 이런 환자는 면밀히 모니터링하여야 하고, 아토르바스타틴 투여를 일시적으로 중단한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[19) 니코틴산 : 니코틴산과 병용하는 경우 골격근 효과의 위험이 증가될 수 있으므로 이 약의 감량을 고려해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[20) 콜키신 : 비록 아토르바스타틴과 콜키신의 약물상호작용에 대한 시험은 수행되지 않았지만, 횡문근융해를 포함한 근육병증의 사례가 이 약과 콜키신과의 병용투여에서 보고되었고, 이 약과 콜키신과 같이 처방 시 주의가 요구된다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[21) 겜피브로질: HMG-CoA 환원효소 억제제는 겜피브로질과 병용 시 증가된 근육병증/횡문근융해 위험으로 인해, 겜피브로질과 이 약의 병용은 피해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[22) 기타 : 임상시험에서 아토르바스타틴은 혈압강하제 및 에스트로겐 대체요법 약물들과 임상적으로 유의한 상호작용 없이 병용투여되었다. 특정 약물과의 약물상호작용에 대한 연구는 시행되지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[23) 다른 피브레이트계 약물 : 다른 피브레이트계 약물과 병용투여했을 때 근병증 위험이 있다고 알려져 있기 때문에 주의하여 투여해야 한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[24) 답토마이신: 답토마이신과 HMG-CoA 환원효소 억제제를 병용투여 시 근육병증 및/ 또는 횡문근융해의 위험이 증가될 수 있다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[25) 병용약물이 아토르바스타틴의 약동학에 미치는 영향 및 아토르바스타틴이 병용약물의 약동학에 미치는 영향을 아래의 표에 요약하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<thead> 
 <tr> 
  <td colspan="4" style="width:100%"> <p style="margin-left:17.85pt; margin-right:0cm; text-align:center">병용약물이 아토르바스타틴의 약동학에 미치는 영향</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">병용약물 및 투여용량</p> </td> 
  <td colspan="3" style="border-color:#000000 windowtext windowtext #000000; width:58.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">아토르바스타틴</p> </td> 
 </tr> 
</thead> 
<tbody> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">&nbsp;</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">용량 (mg)</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">AUC 비율<sup>&amp;</sup></p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">C<sub>max</sub> 비율<sup>&amp;</sup></p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm"><sup>#</sup>시클로스포린 5.2 mg/kg/day, 안정적인 용량</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm">10 mg 1일 1회를 28일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">8.7</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">10.7</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm"><sup>#</sup>티프라나비르 500 mg 1일 2회/리토나비르 200 mg 1일 2회, 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm">10 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">9.4</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">8.6</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"><sup>#</sup>글레카프레비르 400&nbsp;mg 1일 1회/피브렌타스비르 120 mg 1일 1회, 7일간 투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%">10 mg 1일 1회, 7일간 투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 8.3</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;22.0</td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>텔라프레비르 750 mg 매 8시간마다, 10일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">20 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">7.9</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">10.6</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"><sup>#</sup>엘바스비르 50 mg 1일 1회/그라조프레비르 200 mg 1일 1회, 13일간 투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%">10 mg 단회투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 1.95</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;&nbsp;&nbsp; 4.3</td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>보세프레비르 800 mg 1일 3회, 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.3</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.7</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>로피나비르 400 mg 1일 2회/리토나비르 100 mg 1일 2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">20 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">5.9</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.7</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#, ‡</sup>사퀴나비르 400 mg 1일 2회/리토나비르 400 mg 1일 2회, 15일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.9</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.3</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>클래리트로마이신 500 mg 1일2회, 9일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">80 mg 1일 1회, 8일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.5</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">5.4</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>다루나비르 300 mg 1일 2회/리토나비르 100 mg 1일 2회, 9일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.4</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.2</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>이트라코나졸 200 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">3.3</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.20</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"><sup>#</sup>레테르모비르 480 mg 1일 1회, 10일간 투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%">20 mg 단회 투여</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 3.29</td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 2.17</td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>포삼프레나비르 700 mg 1일 2회/리토나비르 100 mg 1일 2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.5</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.8</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>포삼프레나비르 1400 mg 1일2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.3</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">4.0</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>넬피나비르 1250 mg 1일 2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 28일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.74</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.2</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>자몽주스, 240 mL 1일 1회*</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.37</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.16</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">딜티아젬 240 mg 1일 1회, 28일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.51</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.00</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">에리트로마이신 500 mg 1일 4회, 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.33</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.38</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">암로디핀 10 mg, 단회 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">80 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.18</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.91</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">시메티딘 300 mg 1일 4회, 2주간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 2주간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.00</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.89</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">콜레스티폴 10 g 1일 2회, 24주간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 1일 1회, 8주간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">NA</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.74**</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">마록스티시<sup>®</sup> 30 mL 1일 4회, 17일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 15일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.66</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.67</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">에파비렌즈 600 mg 1일 1회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg, 3일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.59</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.01</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>리팜피신 600 mg 1일 1회, 7일간 투여 (병용투여)<sup>†</sup></p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.12</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">2.9</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>리팜피신 600 mg 1일 1회, 5일간 투여 (개별적으로 투여)<sup>†</sup></p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.20</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.60</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>겜피브로질 600 mg 1일2회, 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.35</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.00</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:41.04%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup>페노피브레이트 160 mg 1일 1회, 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:26.08%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.86%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.03</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:16.02%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.02</p> </td> 
 </tr> 
 <tr> 
  <td colspan="4" style="border-color:#000000 windowtext windowtext; width:100%"> <p style="margin-left:8.1pt; margin-right:0cm; text-align:left"><sup>&amp;</sup> 아토르바스타틴 단독투여시 대비 아토르바스타틴과 병용약물 투여시의 비율.</p> <p style="margin-left:8.1pt; margin-right:0cm; text-align:left"><sup>#</sup> 임상적 유의성은 5. 일반적 주의 및 6. 상호작용 참고.</p> <p style="margin-left:8.1pt; margin-right:0cm; text-align:left">* 과도한 자몽주스 섭취(≥ 750 mL-1.2 L/day)시, 아토르바스타틴의 AUC(AUC 비율: 2.5)가 증가됨이 보고되었다.</p> <p style="margin-left:8.1pt; margin-right:0cm; text-align:left">** 약물투여의 8-16 시간 후에 단회 채취한 시료에 근거한 비율</p> <p style="margin-left:8.1pt; margin-right:0cm; text-align:left"><sup>†</sup><sup> </sup>리팜피신의 이중 상호작용 기전 때문에 아토르바스타틴과 리팜피신을 병용투여시 동시에 투여하는 것이 권장되며, 리팜피신 투여 후 아토르바스타틴을 나중에 투여하면 아토르바스타틴의 혈장 농도가 유의미하게 감소한다.</p> <p style="margin-left:8.65pt; margin-right:0cm; text-align:left"><sup>‡</sup> 이 시험에서 투여된 사퀴나비르와 리토나비르 병용용량은 임상적으로 쓰이는 용량이 아니다. 임상적으로 사용되는 용량에서의 아토르바스타틴 노출 증가는 이 시험에서 관찰된 것 보다 더 높을 것이다. 따라서, 주의를 기울여야 하며, 필요한 최저 용량이 사용되어야 한다.</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
      <PARAGRAPH tagName="table" textIndent="0" marginLeft=""><![CDATA[<tbody> 
 <tr> 
  <td colspan="4" style="width:100%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">아토르바스타틴이 병용약물의 약동학에 미치는 영향</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">아토르바스타틴</p> </td> 
  <td colspan="3" style="border-color:#000000 windowtext windowtext #000000; width:72.76%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">병용약물 및 투여용량</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">&nbsp;</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">약물/용량 (mg)</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">AUC 비율<sup>&amp;</sup></p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">C<sub>max</sub> 비율<sup>&amp;</sup></p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">80 mg 1일 1회, 15일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">안티피린 600 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.03</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.89</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">80 mg 1일 1회, 10일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">디곡신 0.25 mg 1일 1회, 20일간 투여<sup>#</sup></p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.15</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.20</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">40 mg 1일 1회, 22일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm">경구피임제 1일 1회, 2달간 투여</p> <p style="margin-left:0cm; margin-right:0cm">- 노르에티스테론 1 mg</p> <p style="margin-left:0cm; margin-right:0cm; text-align:left">- 에티닐에스트라디올 35 μg</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">&nbsp;</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.28</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.19</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">&nbsp;</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.23</p> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.30</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 단회투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">티프라나비르 500 mg 1일 2회/리토나비르 200 mg 1일 2회 7일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">1.08</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.96</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">포삼프레나비르 1400 mg 1일 2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.73</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.82</p> </td> 
 </tr> 
 <tr> 
  <td style="border-color:#000000 windowtext windowtext; width:27.24%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">10 mg 1일 1회, 4일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:36.82%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left">포삼프레나비르 700 mg 1일 2회/리토나비르 100 mg 1일 2회, 14일간 투여</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.98%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.99</p> </td> 
  <td style="border-color:#000000 windowtext windowtext #000000; width:17.96%"> <p style="margin-left:0cm; margin-right:0cm; text-align:center">0.94</p> </td> 
 </tr> 
 <tr> 
  <td colspan="4" style="border-color:#000000 windowtext windowtext; width:100%"> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>&amp; </sup>아토르바스타틴 단독투여시 대비 아토르바스타틴과 병용약물 투여시의 비율.</p> <p style="margin-left:0cm; margin-right:0cm; text-align:left"><sup>#</sup> 임상적 유의성은 6. 상호작용 참고</p> </td> 
 </tr> 
</tbody>]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="7. 임부 및 수유부에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 이 약의 임신 중 사용은 금기이다. 가임여성은 적절한 피임방법을 강구하여야 한다. 임신 확인 시 이 약 사용을 중단해야 한다. 대신 환자 개별에 대한 치료 필요성을 고려해야 한다. 이 약은 임신할 가능성이 없는 경우 및 태아에 대한 잠재적 위험성을 알려준 후에만 가임 연령의 여성에게 투여한다. 또한, 고지질혈증 치료는 일반적으로 임신 중 필요하지 않다. 죽상동맥경화증은 만성적 과정이며, 임신 중 지질 감소제 투여를 중단하여도 환자 대부분의 경우 일차성 고지질혈증의 장기적 치료 결과에 미치는 영향은 적다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 이 약의 수유 중 사용은 금기이다. 랫트 대상 연구에서 아토르바스타틴 및/또는 대사 산물은 수유 중인 랫트의 유즙에 존재한다. 동물 유즙에 약물이 존재하는 경우 약물이 사람 모유에도 존재할 가능성이 높다. 이 약을 비롯한 스타틴 약물은 콜레스테롤 합성을 감소시키며, 기타 콜레스테롤 파생 생물학적 활성 물질의 합성 또한 감소시킬 가능성이 있으며, 수유중인 유아에 이상반응이 나타날 수 있으므로, 아토르바스타틴을 복용중인 여성은 수유를 해서는 안 된다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="8. 소아에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 18세 미만의 소아에 대하여 52주 이상 투여기간 동안의 안전성ㆍ유효성은 연구되지 않았으며, 심혈관계 결과에 대한 장기적인 영향은 알려지지 않았다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 소아환자에 관한 약동학 자료는 없다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="9. 고령자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[65세 이상의 건강한 노인의 경우 아토르바스타틴의 혈장농도는 젊은 성인군에 비해 더 높게 나타났으나(Cmax 40 %증가, AUC 30 %증가), LDL-콜레스테롤 저하효과는 젊은 성인군과 유사하였다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[고령자는 이 약 관련 근육병 및 횡문근 융해의 위험 인자이다. 고령 환자 대상 용량 선택 시 간, 신장, 심장 기능 저하 빈도가 더 높으며, 기저 질환 또는 기타 약물 치료의 빈도가 높으며, 근병증 위험성이 더 높다는 사실을 인지하여 신중해야 한다. 약을 투여 중인 고령 환자를 대상으로 근병증 위험성 증가를 관찰해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="10. 신장 장애 환자에 대한 투여">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[신장 장애는 근병증 및 횡문근 융해의 위험 인자이므로 신장 장애 환자를 대상으로 근병증 발생을 관찰해야 한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="11. 과량투여시의 처치">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[아토르바스타틴 과량복용에 적용할 수 있는 특별한 처치방법은 없다. 과량복용 시 환자는 반드시 증상적으로 치료하여야 하며 필요시 대증요법을 시행하여야 한다. 간기능 검사 및 혈청 CK치를 모니터링하여야 한다. 광범위하게 혈장단백 결합을 하기 때문에 혈액투석은 아토르바스타틴의 청소율을 유의하게 증가시키지 않는다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="12. 보관 및 취급상의 주의사항">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 어린이의 손이 닿지 않는 곳에 보관한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 의약품을 원래 용기에서 꺼내어 다른 용기에 보관하는 것은 의약품 오용에 의한 사고 발생이나 의약품 품질 저하의 원인이 될 수 있으므로 원래의 용기에 넣고 꼭 닫아 보관한다.]]></PARAGRAPH>
    </ARTICLE>
    <ARTICLE title="13. 기타">
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[1) 발암성, 변이성, 수태능 : 아토르바스타틴은 kg당 mg으로 환산한 체중 기준으로 인체의 최고용량 (80 mg/day)의 63배 용량, 즉 AUC 수치 0-24를 기준으로 8～16배 고용량을 사용한 랫트 실험에서 발암성이 없었다. Kg당 mg으로 환산한 체중기준으로 인체사용 최고용량보다 250배 높은 용량을 투여한 2년간의 마우스 시험 결과는 최고용량 사용군에서 수컷은 간세포선종, 암컷은 간세포암의 발생율이 증가하였다. 전신노출은 AUC0-24 에 기준 6～11배 높았다. 이 계열의, 화학적으로 유사한 모든 다른 약물은 마우스 및 랫트에 kg당 mg으로 환산한 체중 기준으로 해당 임상최고권장용량의 12～125 배 반복투여에서 종양을 유발하였다. 4종의 시험관내 실험 및 1종의 인체내 시험에서 이 약은 대사활동의 여부에 관계없이 돌연변이 가능성을 보이지 않았다. 아토르바스타틴은 Salmonella typhimurium 및 Escherichia coli를 이용한 Ames test 및 Chinese 햄스터 폐세포를 이용한 시험관내 HGPRT forward mutation assay에서 음성이었다. 아토르바스타틴은 시험관내 Chinese 햄스터 폐세포실험에서 염색체 이상을 유의적으로 증가시키지 않았고, 생체내 마우스 소핵실험에서 음성이었다. 아토르바스타틴을 최고 175 mg/kg/day까지 투여한 수컷 랫트 혹은 최고 225 mg/kg/day까지 투여한 암컷 랫트에서 수태능 혹은 생식능에 부정적인 영향은 없었다. 이 용량은 kg당 mg으로 환산한 인체사용 최고권장용량의 100～140배 용량이었다. 수컷 랫트에 대한 생식독성실험에서 11주 동안 100 mg/kg/day 투여 시 정자수 감소, 정자운동량 감소 및 정자이상이 증가되었다. 10, 40, 120 mg/kg 용량의 아토르바스타틴을 2년간 개에 투여 시 정자 혹은 정액 파라미터, 생산 기관의 조직병리에 부정적인 영향은 없었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="" marginLeft=""><![CDATA[2) 중추신경계 독성 : 이 계열의 화학적으로 유사한 약물(인체최대투여용량의 약 30배)에 해당되는 약물을 투여한 개에서 용량 의존적으로 시신경변성(망막슬상 섬유의 왈러변성)을 유발한다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(1) 120 mg/kg/day(인체최대투여용량의 약 16배)로 3개월 간 투여한 암컷 개에서 뇌출혈이 관찰되었다. 280 mg/kg/day까지 용량을 증가시켜 투여한 암컷 개에서 11주 후에 뇌출혈 및 시신경 공포형성이 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(2) 2년간 시험의 수컷 개(2마리: 10 mg/kg/day, 120 mg/kg/day)에서 단회 강직성경련이 관찰되었다.]]></PARAGRAPH>
      <PARAGRAPH tagName="p" textIndent="0" marginLeft="3"><![CDATA[(3) 중추신경계 혈관손상(혈관주위 출혈, 부종 및 혈관주위 공간에서의 단핵세포 침윤)이 이 계열의 다른 약물들이 투여된 개에서도 관찰된다.]]></PARAGRAPH>
    </ARTICLE>
  </SECTION>
</DOC>
```
