import { useRef } from 'react';

export default function Prompter({
    prompt, setPrompt,
    imageBase, setImageBase,
    controlNetImageBase, setControlNetImageBase,
    doSubmit,
    disableSubmit
}) {
    const inputImageBaseFileRef = useRef(null);
    const inputControlNetFileRef = useRef(null);

    const selectImageBaseFile = () => {
        inputImageBaseFileRef.current.click();
    }

    const selectControlNetImageBaseFile = () => {
        inputControlNetFileRef.current.click();
    }

    const setSelectedImageBaseFile = (e) => {
        setImageBase(e.target.files[0]);
    };

    const setSelectedImageControlNetBaseFile = (e) => {
        setControlNetImageBase(e.target.files[0]);
    };

    return (
        <div className='h-[30%] max-h-[30%] overflow-y-auto'>
            <section className='w-full bg-[#fdfffc] text-[#1d1d1d] flex items-center justify-center'>
                <div className='max-w-[1144px]'>
                    {/* Prompt Container */}
                    <div>
                        <div className='border-1 border-[#1d1d1d3e] w-full min-w-[50vw] rounded-3xl px-4 shadow-md'>
                            <textarea
                                id="prompt"
                                name="prompt"
                                required
                                placeholder='Deja volar tu imaginación'
                                value={prompt}
                                onChange={(e) => setPrompt(e.target.value)}
                                rows={1}
                                className='w-full mt-3 resize-none overflow-hidden focus:outline-none focus:ring-0 text-lg bg-transparent'
                                onInput={(e) => {
                                    e.target.style.height = "auto";
                                    e.target.style.height = `${e.target.scrollHeight}px`;
                                }}
                            />
                            <div className="grid grid-cols-2 gap-6 mb-4">
                                {/* Left-aligned buttons */}
                                <div className="flex justify-start">

                                    <div className="ml-1 group relative inline-block">
                                        <input type="file" onChange={setSelectedImageBaseFile} accept='image/*' ref={inputImageBaseFileRef} className='hidden'></input>
                                        <button className={`${imageBase ? 'bg-[#1d1d1d] text-[#f5f4f3]' : 'bg-[#f5f4f3] text-[#1d1d1d]'} text-xl size-12 rounded-full mt-4 flex items-center justify-center cursor-pointer`}
                                            onClick={selectImageBaseFile}>
                                            +
                                        </button>
                                        <div className="absolute left-1/2 -translate-x-1/2 mt-2 w-max px-3 py-1 text-sm text-white bg-black rounded opacity-0 group-hover:opacity-100 transition-opacity z-10">
                                            {imageBase?.name}
                                        </div>
                                    </div>


                                    <div className="ml-1 group relative inline-block">
                                        <input type="file" onChange={setSelectedImageControlNetBaseFile} accept='image/*' ref={inputControlNetFileRef} className='hidden'></input>
                                        <button className={`${controlNetImageBase ? 'bg-[#1d1d1d] text-[#f5f4f3]' : 'bg-[#f5f4f3] text-[#1d1d1d]'} text-xl size-12 rounded-full mt-4 flex items-center justify-center cursor-pointer`}
                                            onClick={selectControlNetImageBaseFile}>
                                            CN
                                        </button>
                                        <div className="absolute left-1/2 -translate-x-1/2 mt-2 w-max px-3 py-1 text-sm text-white bg-black rounded opacity-0 group-hover:opacity-100 transition-opacity z-10">
                                            {controlNetImageBase?.name}
                                        </div>
                                    </div>
                                </div>

                                {/* Right-aligned arrow button */}
                                <div className="flex justify-end">
                                    <button disabled={disableSubmit} className="bg-[#1d1d1d] text-[#fdfffc] size-12 rounded-full mt-4 flex items-center justify-center cursor-pointer" onClick={doSubmit}>
                                        <svg
                                            xmlns="http://www.w3.org/2000/svg"
                                            className="w-6 h-6"
                                            fill="currentColor"
                                            viewBox="0 0 16 16"
                                        >
                                            <path
                                                fillRule="evenodd"
                                                d="M4 8a.5.5 0 0 1 .5-.5h5.793L8.146 5.354a.5.5 0 1 1 .708-.708l3 3a.5.5 0 0 1 0 .708l-3 3a.5.5 0 0 1-.708-.708L10.293 8.5H4.5A.5.5 0 0 1 4 8"
                                            />
                                        </svg>
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>
        </div>
    )
}