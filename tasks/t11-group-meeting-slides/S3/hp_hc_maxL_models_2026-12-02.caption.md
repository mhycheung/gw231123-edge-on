# $h_+$ against $h_\times$ through the whole merger and ringdown of GW231123, max-L sample of five waveform models

Same figure as `tasks/t05-other-wf-edge-on/S3/hp_hc_maxL_models_2026-11-26.png` (see its caption for the data, models, normalisation, colours and the Hanford/Livingston antenna-pattern lines), with one change: each curve now runs from $-150$ ms before the peak of $\sqrt{h_+^2+h_\times^2}$ until that amplitude stays below 1 % of its peak, instead of stopping at $+100$ ms. End times: NRSur7dq4 $+106$ ms, IMRPhenomTPHM $+197$ ms, IMRPhenomXO4a $+98$ ms, IMRPhenomXPHM-SpinTaylor $+101$ ms, SEOBNRv5PHM $+130$ ms; each colour bar spans its own range.

Why: the IMRPhenomTPHM max-L waveform keeps 45–90 % of its peak amplitude until about $+90$ ms and is still at 24 % at $+100$ ms (measured), so the old window cut its curve off before the ringdown; its own $t=0$ lies 44 ms after the amplitude peak (NRSur7dq4: 4 ms). Why TPHM's decay starts that late is not known (not tested). With the full window every curve spirals into the origin.

SEOBNRv5PHM: read from t05's cached pyseobnr output for the same sample (input parameters checked equal), as pyseobnr is not in the project environment.

Script: `lissajous_full.py`.
