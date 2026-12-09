import requests
from bs4 import BeautifulSoup
from datetime import datetime

now = datetime.now()

# Format the date to a long date format
DATE = now.strftime("%B %d, %Y")

COLLECTIONS = "saapps,sagrants,arapps,brapps,caapps,coapps,crapps,cuapps,mxapps,uyapps,usapps,auapps,cnapps,hkapps,idapps,jpapps,krapps,phapps,sgapps,twapps,vnapps,atapps,beapps,bgapps,hrapps,czapps,dkapps,epapps,eeapps,fiapps,frapps,ddapps,deapps,gbapps,grapps,inapps,ieapps,luapps,maapps,nlapps,noapps,ptapps,roapps,ruapps,rsapps,skapps,zaapps,esapps,seapps,chapps,tnapps,trapps,woapps,brgrants,cagrants,cugrants,mxgrants,usgrants,augrants,cngrants,hkgrants,jpgrants,krgrants,mygrants,mngrants,nzgrants,phgrants,sggrants,sugrants,twgrants,thgrants,vngrants,apgrants,amgrants,atgrants,bygrants,begrants,bggrants,hrgrants,czgrants,csgrants,dkgrants,epgrants,eegrants,eagrants,figrants,frgrants,gegrants,ddgrants,degrants,gbgrants,grgrants,gcgrants,hugrants,isgrants,ingrants,iegrants,ilgrants,itgrants,lvgrants,ltgrants,lugrants,mdgrants,mcgrants,magrants,nlgrants,nogrants,oagrants,plgrants,ptgrants,rogrants,rugrants,rsgrants,skgrants,sigrants,esgrants,segrants,chgrants,uagrants,auinnov,inpadoc,arutils,brutils,crutils,cnutils,hkutils,jputils,krutils,mnutils,twutils,atutils,byutils,bgutils,hrutils,czutils,dkutils,eeutils,deutils,ieutils,mdutils,plutils,ptutils,routils,ruutils,rsutils,skutils,siutils,esutils,trutils,uautils"

#RETRIEVEFIELDS = 'id,pan,pn,pd,pr,prd,cip,an,ad,co,fam,ceed,racc,ti,cl,abo,pa,in,tid,cpc,ic,grant,ls,fammembers,ltg'
RETRIEVEFIELDS = "pan,cuppaa,pry,py,prc,grant,ki,famct,famcct,famctd,cdfs,cifs,caid"
#RETRIEVEFIELDS = "pan,cc,ay,py,pn,pn"
#RETRIEVEFIELDS='pao,pa,paf,co,cuppaa,copaa,ck,pn,pd,pca,rpa,rpac,rpn,pca'

#FILTER_FAMILY = 'expand:derwent-family@earliest'
#FILTER_FAMILY = 'expand:inpadocFamily'
#FILTER_FAMILY = 'expand:derwentFamily'
#FILTER_FAMILY = 'expand:derwent-family@earliest'
#FILTER_FAMILY = 'expand:derwent-family@latest'
#FILTER_FAMILY = 'collapse:onePerApplication@latest'
#FILTER_FAMILY = 'collapse:onePerApplication'
#FILTER_FAMILY = 'collapse:derwentFamily@latest'
#FILTER_FAMILY = 'collapse:derwentFamily@earliest'
#FILTER_FAMILY = 'collapse:inpadocFamily@earliest'
#FILTER_FAMILY = 'collapse:derwentFamily'

AI_IPAPI = "(aisq=\"(A low-pressure EGR valve comprising:a fresh air inlet;an exhaust gas inlet;an outlet, which is connected or can be connected to a compressor; and at least one throttling device for influencing a fresh air quantity flowing in through the fresh air inlet and an exhaust gas quantity flowing in through the exhaust gas inlet; wherein a connecting surface situated between the outlet and the exhaust gas inlet is shaped in such a way that condensate flows from the outlet to the exhaust gas inlet.)\")"

#AI_IPAPI = "(aisq=\"pizza delivery driverless that also takes payment\")"

rename_cols =   {
  "an": "Application Number",
  "ad": "Application Date",
  "id": "Derwent GUID",
  "pry": "Priority Application Year",
  "py": "Publication Year",
  "pan": "DWPI Accession number",
  "ay": "Filing Year",
  "cc": "Active in (ISO Code)",
  "prc": "Priority Country/Region",
  "prd": "Priority Date",
  "pr": "Priority Number",
  "ceed": "Est. Expiration Date",
  "cuppaa": "Ultimate Parent",
  "ti": "Title",
  "tid": "DWPI Title",
  "in": "Inventor",
  "pn": "Publication Number",
  "pa": "Patent Assignee",
  "pao": "Patent Assignee Original",
  "abe": "Abstract",
  "cl1": "First Claim",
  "cl": "All Claims",
  "pd": "Publication Date",
  "ki": "Kind Code",
  "famct": "DWPI Family Count of Members",
  "famcct": "DWPI Family Count of Countries/Regions",
  "famctd": "INPADOC Family Count of Members",
  "cdfs": "DWPI Family Status",
  "cifs": "INPADOC Family Status",
  "caid": "Document Level Status",
  "nov": "DWPI Novelty",
  "dtd": "DWPI Detailed Description",
  "act": "DWPI Activity",
  "mec": "DWPI Mechanism of Action",
  "use": "DWPI Use",
  "adv": "DWPI Advantage",
  "drw": "DWPI Drawing Description",
  "tfs": "DWPI Technology Focus",
  "pn:docdb": "DocDB Family Number",
  "ab": "Abstract"
}