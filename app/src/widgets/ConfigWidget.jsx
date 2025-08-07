import { useState } from "react";
import Slider from "../components/Slider";
import Combobox from "../components/Combobox";
import Textarea from "../components/Textarea";
import Number from "../components/Number";
import { ControlNetModels, ControlNetXLModels } from "../consts/control_net_available_models";
import { IpAdapterModels, IpAdapterXLModels } from "../consts/ip_adapter_available_models";
import { StableDiffusionModels, StableDiffusionXLModels } from "../consts/stable_diffusion_available_models";
import { SchedulerTypes } from "../consts/scheduler_available";

export default function ConfigWidget({
    seed, onSeedChange,
    width, onWidthChange,
    height, onHeightChange,
    promptGuidanceScale, onPromptGuidanceScaleChange,
    ipAdapterGuidanceScale, onIpAdapterGuidanceScaleChange,
    controlNetGuidanceScale, onControlNetGuidanceScaleChange,
    negativePrompt, onNegativePromptChange,
    diffusionSteps, onDiffusionStepsChange,

    diffusionModel, onDiffusionModelChange,
    ipAdapterModel, onIpAdapterModelChange,
    controlNetModel, onControlNetModelChange,
    schedulerType, onSchedulerTypeChange
}) {

    const [controlNetOptions, setControlNetOptions] = useState(ControlNetModels);
    const [ipAdapterOptions, setIpAdapterOptions] = useState(IpAdapterModels);

    const selectStableDiffusionModel = (model) => {
        onDiffusionModelChange(model);
        if (StableDiffusionModels.find(sd => sd.value === model) !== undefined) {
            setControlNetOptions(ControlNetModels);
            setIpAdapterOptions(IpAdapterModels);
            checkControlNetDisplay();
            checkIpAdapterDisplay();
            return;
        }
        setControlNetOptions(ControlNetXLModels);
        setIpAdapterOptions(IpAdapterXLModels);
        checkControlNetDisplay();
        checkIpAdapterDisplay();
    };

    return (
        <div className="border-r border-gray-200 pt-2 pb-7">
            <p className="p-4 text-xl">Configuraciones básicas</p>
            {/* Semilla */}
            <Number title={'Semilla (Cambia el número para obtener diferentes resultados):'} stateValue={seed} onChange={(e) => onSeedChange(e)}></Number>
            {/* Image Width */}
            <Number title={'Ancho de la imagen (px):'} stateValue={width} onChange={(e) => onWidthChange(e)}></Number>
            {/* Image Height */}
            <Number title={'Alto de la imagen (px):'} stateValue={height} onChange={(e) => onHeightChange(e)}></Number>
            {/* Prompt scale */}
            <Slider max={12} min={5} stateValue={promptGuidanceScale} title={'Influencia del prompt (Mientras más alta el modelo se guiará más del texto de entrada. Si se usa imagen base el resultado no tendrá muchos cambios):'}
                onChange={(e) => onPromptGuidanceScaleChange(e)}></Slider>
            {/* IP-Adapter scale */}
            <Slider max={10} min={0} stateValue={ipAdapterGuidanceScale} title={'Influencia de la imagen base (Mientras más alta el resultado será más fiel al contenido de la imagen original):'}
                onChange={(e) => onIpAdapterGuidanceScaleChange(e)}></Slider>
            {/* ControlNet scale */}
            <Slider max={100} min={1} stateValue={controlNetGuidanceScale} title={'Influencia de imagen de referencia (Si se usa imagen base el resultado no se verá afectado):'}
                onChange={(e) => onControlNetGuidanceScaleChange(e)}></Slider>
            {/* Prompt negativo */}
            <Textarea title={'¿Qué quieres evitar en el resultado? (Prompt negativo)'} height={150} stateValue={negativePrompt} onChange={(e) => onNegativePromptChange(e)}></Textarea>
            {/* Pasos de inferencia */}
            <Slider max={50} min={20} stateValue={diffusionSteps} title={'Calidad de difusión (Mientras más alta más costo):'} onChange={(e) => onDiffusionStepsChange(e)}></Slider>

            <hr className="mb-[10px] mt-[10px] pl-[10px] pr-[10px] border-t-1 border-[#ddd]"></hr>

            <p className="p-4 text-xl">Configuraciones avanzadas</p>
            {/* Modelo de difusion */}
            <Combobox title={'Modelo de difusión:'} stateValue={diffusionModel} options={[...StableDiffusionModels, ...StableDiffusionXLModels]} onSelect={(e) => selectStableDiffusionModel(e)} ></Combobox>
            {/* Modelo ControlNet */}
            <Combobox title={'Modelo de ControlNet'} stateValue={controlNetModel} options={[{ value: '-', label: 'No seleccionado' }, ...controlNetOptions]}
                onSelect={onControlNetModelChange}></Combobox>
            {/* Modelo IP-Adapter */}
            <Combobox title={'Modelo de IP-Adapter'} stateValue={ipAdapterModel} options={[{ value: '-', label: 'No seleccionado' }, ...ipAdapterOptions]}
                onSelect={onIpAdapterModelChange}></Combobox>
            {/* Scheduler */}
            <Combobox title={'Scheduler utilizado'} stateValue={schedulerType} options={[{ value: '-', label: 'Auto' }, ...SchedulerTypes]}
                onSelect={onSchedulerTypeChange}></Combobox>
        </div>
    );
}