from WMCore.Configuration import Configuration
config = Configuration()

config.section_("General")
config.General.requestName = 'GNucleus-QCD_Pthat30_UPC_5p36TeV_pythia8_JRA'
config.General.workArea = 'crab_projects'

config.section_("JobType")
config.JobType.pluginName = 'Analysis'  
config.JobType.psetName = 'run_JRA_cfg.py'
config.JobType.allowUndistributedCMSSW = True
# config.JobType.maxMemoryMB = 5000

config.section_("Data")
config.Data.inputDataset = '/GNucleus-QCD_Pthat30_5p36TeV_pythia8/HINPbPbSpring23MiniAOD-NoPU_UPC_UPC_132X_mcRun3_2023_realistic_HI_v9-v2/MINIAODSIM'
# config.Data.inputDataset = '/GNucleus-QCD-PhotonBeamA_Pthat0_UPC_5p36TeV_pythia8/HINPbPbSpring23MiniAOD-NoPU_UPC_UPC_132X_mcRun3_2023_realistic_HI_v9-v3/MINIAODSIM'
# config.Data.inputDataset = '/GNucleus-QCD-PhotonBeamB_Pthat0_UPC_5p36TeV_pythia8/HINPbPbSpring23MiniAOD-NoPU_UPC_UPC_132X_mcRun3_2023_realistic_HI_v9-v2/MINIAODSIM'
# config.Data.splitting = 'FileBased'
config.Data.splitting = 'LumiBased'
config.Data.unitsPerJob = 12 # 23 for pthat0, 12 for pthat5+
config.Data.publication = False

config.section_("Site")
config.Site.storageSite = 'T3_KR_KNU'
