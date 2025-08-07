import { useState } from 'react'
import axios from 'axios';
import ConfigWidget from './widgets/ConfigWidget';
import Prompter from './widgets/Prompter';
import Chat from './widgets/Chat';

function App() {
  //Reactive controls
  const [collapsedMenu, setCollapseMenu] = useState(true);

  //Model configurations
  const [seed, setSeed] = useState(42);
  const [width, setWidth] = useState(512);
  const [height, setHeight] = useState(704);
  const [ipAdapterGuidanceScale, setIpAdapterGuidanceScale] = useState(7);
  const [promptGuidanceScale, setPromptGuidanceScale] = useState(8);
  const [controlNetGuidanceScale, setControlNetGuidanceScale] = useState(1);
  const [diffusionSteps, setDiffusionSteps] = useState(30);
  const [negativePrompt, setNegativePrompt] = useState('');

  const [diffusionModel, setDiffusionModel] = useState('sd_xl_realisticvision');
  const [ipAdapterModel, setIpAdapterModel] = useState('ip_ada_f_f');
  const [controlNetModel, setControlNetModel] = useState('-');
  const [schedulerType, setSchedulerType] = useState('ddim');

  //Chat data
  const [prompt, setPrompt] = useState('');
  const [imageBase, setImageBase] = useState(null);
  const [controlNetImageBase, setControlNetImageBase] = useState(null);
  const [disableSubmit, setDisableSubmit] = useState(false);

  const [resultImagesUrl, setResultImagesUrl] = useState([]);


  const doSubmit = async () => {
    const body = {
      prompt: prompt,
      negative_prompt: negativePrompt,
      stable_diffusion_model: diffusionModel,
      ip_adapter_model: ipAdapterModel === '-' ? undefined : ipAdapterModel,
      ip_adapter_scale: ipAdapterGuidanceScale / 10,
      control_model: controlNetModel === '-' ? undefined : controlNetModel,
      control_guidance_scale: controlNetGuidanceScale,
      num_inference_steps: diffusionSteps,
      guidance_scale: promptGuidanceScale,
      seed: seed,
      width: width,
      height: height,
      scheduler: schedulerType === '-' ? undefined : schedulerType
    };

    try {
      setDisableSubmit(true);

      const formData = new FormData();
      if (imageBase)
        formData.append('ip_adapter_image', imageBase);
      if (controlNetImageBase)
        formData.append('control_image', controlNetImageBase);
      formData.append('data', JSON.stringify(body));

      const respuesta = await axios.post(`http://184.105.217.123:8000/generate`, formData, {
        responseType: 'blob'
      });

      const blobUrl = window.URL.createObjectURL(new Blob([respuesta.data]));
      
      setResultImagesUrl([...resultImagesUrl, blobUrl]);
      setDisableSubmit(false);
    } catch (error) {
      console.error('Error al descargar la imagen:', error);
      setDisableSubmit(false);
    }
  }

  return (
    <div className='h-full'>
      <div className='flex h-full'>
        <div className={`transition-all duration-500 ${collapsedMenu ? 'w-0' : 'w-1/4'} overflow-y-auto`}>
          <div>
            <ConfigWidget
              onSeedChange={(e) => setSeed(e)} seed={seed}
              onWidthChange={(e) => setWidth(e)} width={width}
              onHeightChange={(e) => setHeight(e)} height={height}
              onPromptGuidanceScaleChange={(e) => setPromptGuidanceScale(e)} promptGuidanceScale={promptGuidanceScale}
              onIpAdapterGuidanceScaleChange={(e) => setIpAdapterGuidanceScale(e)} ipAdapterGuidanceScale={ipAdapterGuidanceScale}
              onControlNetGuidanceScaleChange={(e) => setControlNetGuidanceScale(e)} controlNetGuidanceScale={controlNetGuidanceScale}
              onDiffusionStepsChange={(e) => setDiffusionSteps(e)} diffusionSteps={diffusionSteps}
              onNegativePromptChange={(e) => setNegativePrompt(e)} negativePrompt={negativePrompt}

              onDiffusionModelChange={(e) => setDiffusionModel(e)} diffusionModel={diffusionModel}
              onControlNetModelChange={(e) => setControlNetModel(e)} controlNetModel={controlNetModel}
              onIpAdapterModelChange={(e) => setIpAdapterModel(e)} ipAdapterModel={ipAdapterModel}
              onSchedulerTypeChange={(e) => setSchedulerType(e)} schedulerType={schedulerType}

              displayControlNetButtonChange={(e) => setDisplayControlNetButton(e)}
              displayIpAdapterButtonChange={(e) => setDisplayIpAdapterButton(e)}
            />
            <svg
              onClick={() => setCollapseMenu(!collapsedMenu)}
              xmlns="http://www.w3.org/2000/svg"
              className={`transition-all duration-500 w-6 h-6 m-2 absolute top-[5px] ${collapsedMenu ? 'left-0' : 'left-[25%]'} cursor-pointer`}
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
              strokeWidth={2}
            >
              <path strokeLinecap="round" strokeLinejoin="round" d="M4 6h16M4 12h16M4 18h16" />
            </svg>
          </div>

        </div>
        <div className='flex-1'>
          <Chat imagesUrl={resultImagesUrl} generating={disableSubmit}></Chat>
          <Prompter
            imageBase={imageBase} setImageBase={setImageBase}
            controlNetImageBase={controlNetImageBase} setControlNetImageBase={setControlNetImageBase}
            prompt={prompt} setPrompt={setPrompt}
            doSubmit={doSubmit}
            disableSubmit={disableSubmit}
          ></Prompter>
        </div>
      </div>
    </div>
  )
}

export default App
