# -*- coding: utf-8 -*-
"""How far each entry reaches, for the level filter. Everything not listed here is national.
int  works in several countries, or is made up of them      sub  one state, province, region or part of a country
loc  one town, valley or site                                A person has the level of the body or place the person is known for."""
LEVELS = [["int", "International", "Made up of several countries, or with members and work in many."], ["nat", "National", "Works for or across one country."],
          ["sub", "State or regional", "Works for one state, province or region."], ["loc", "Local", "Belongs to one town, valley or site."]]
L = {
 "int": """understanding delval groundcrew csfc
           icua icufon aas un icer euparl norad euroufo mufon uapcheck contactint afrinews uforia tokun uapafrique sse sufs rael aether rahma ashtar cseti exoinst
           p_gairy p_vorilhon p_daniken mufonmaroc ufodap igap icis inexplicata apec ifsb ftimes""",
 "sub": """rnc fcne caufex inovas giup liufon indianagroup
           shanghai guangdong xinjiang guizhou shanxi neimeng jilin srpm ufoquebec ccuq ovnialerte sosovni garpan yukonufo afsrs uforsa prism spiscot uralcouncil cpuce ufobahia
           apimd asepi cife stalker uran nj_uap vt_uap ct_uap nvhwy aqu ufobc uforq vufors tufoic nufon belmeld prcufo phenom uform ufornsw ufoprsa oufoil mora prrg ncas""",
 "loc": """ballena eridani ceimadrid ciove ceoni charlesfort aaovnis ceosi sepic adem safup com quartadim arcadia99 digap cleveland cosmiccircle starlight unisoc oneworld ufokosice
           tauranga naro veronica aesv ufowest malmo cicoani gug aoarosario einsteincuba pifaam stlouis
           taranto hufos bufos aup stpaul ares chateau varginha hakui sanclem lajas denver capilla roswellfest exeter emilcin angelholm mysterypark roswellmus skinwalker mcmen istmus iino hessdalen
           aufosg dalian chengdu beijing vision giantrock storm51 iufoc citd kaokala csiny csila hkufo anomarch chentao eceti""",
}
def add(E):
    K = {q["k"] for q in E}; at = {}
    for l, v in L.items():
        for k in v.split():
            assert k in K and k not in at, k; at[k] = l
    for q in E: q["lv"] = at.get(q["k"], "nat")
