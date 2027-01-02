# FarmaTox: 스페인 허가사항의 프레가발린

스페인 허가번호 1151021015인 프레가발린 제품에서 컴퓨터(Llama 3.3 70B)가 뽑은 178줄 가운데 일부다. 프레가발린 라벨에서 여섯 이상반응(어지러움, 졸림, 두통, 체중 증가, 말초 부종, 흐린 시야)을 찾아, 이름마다 처음 나온 줄을 옮겼다.

출처: [FarmaTox](https://doi.org/10.5281/zenodo.25165131), CC BY 4.0, 2027-01-02에 받음. 원문은 스페인 의약품청(AEMPS)의 CIMA 자료다.

| 우리말(붙인 것) | 이상반응 | 몸의 계통 | 빈도 | 빈도를 얻은 곳 |
|---|---|---|---|---|
| 어지러움 | Mareos | Trastornos del sistema nervioso | Muy frecuente | texto |
| 졸림 | Somnolencia | Trastornos del sistema nervioso | Muy frecuente | texto |
| 두통 | Cefalea | Trastornos del sistema nervioso | Muy frecuente | texto |
| 말초 부종 | Edema periférico | Trastornos generales y alteraciones en el lugar de administración | Frecuente | texto |
| 흐린 시야 | Visión borrosa | Trastornos oculares | Frecuente | texto |

빈도는 Muy frecuente(매우 흔함), Frecuente(흔함)처럼 구간 이름으로 적혀 있다. 원문 문장과 MedDRA 번호는 없다. 이 이름으로는 찾지 못한 것: 체중 증가.

## 원본 줄 그대로

```json
{"파일": "salida_70b/resultados/71fe0c8246e5092a7472e2a4bc43514b.json", "줄": {"reaccion": "Mareos", "sistema": "Trastornos del sistema nervioso", "sistema_fuente": "texto", "principio_activo": "pregabalin", "pa_fuente": "seccion", "frecuencia": "Muy frecuente", "frecuencia_fuente": "texto"}}
{"파일": "salida_70b/resultados/71fe0c8246e5092a7472e2a4bc43514b.json", "줄": {"reaccion": "Somnolencia", "sistema": "Trastornos del sistema nervioso", "sistema_fuente": "texto", "principio_activo": "pregabalin", "pa_fuente": "seccion", "frecuencia": "Muy frecuente", "frecuencia_fuente": "texto"}}
{"파일": "salida_70b/resultados/71fe0c8246e5092a7472e2a4bc43514b.json", "줄": {"reaccion": "Cefalea", "sistema": "Trastornos del sistema nervioso", "sistema_fuente": "texto", "principio_activo": "pregabalin", "pa_fuente": "seccion", "frecuencia": "Muy frecuente", "frecuencia_fuente": "texto"}}
{"파일": "salida_70b/resultados/71fe0c8246e5092a7472e2a4bc43514b.json", "줄": {"reaccion": "Edema periférico", "sistema": "Trastornos generales y alteraciones en el lugar de administración", "sistema_fuente": "texto", "principio_activo": "pregabalin", "pa_fuente": "seccion", "frecuencia": "Frecuente", "frecuencia_fuente": "texto"}}
{"파일": "salida_70b/resultados/71fe0c8246e5092a7472e2a4bc43514b.json", "줄": {"reaccion": "Visión borrosa", "sistema": "Trastornos oculares", "sistema_fuente": "texto", "principio_activo": "pregabalin", "pa_fuente": "seccion", "frecuencia": "Frecuente", "frecuencia_fuente": "texto"}}
```
