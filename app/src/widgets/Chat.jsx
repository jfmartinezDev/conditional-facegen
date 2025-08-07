import { useEffect, useRef } from 'react';
import loading from './../assets/loading.gif';

export default function Chat({ imagesUrl, generating }) {
    
    const containerRef = useRef(null);

    useEffect(() => {
        if(containerRef.current) {
            containerRef.current.scrollTop = containerRef.current.scrollHeight;
        }
    }, [imagesUrl]);

    const downloadPicture = (uri) => {
        const link = document.createElement('a');
        link.href = uri;
        link.setAttribute('download', 'imagen.jpg');
        document.body.appendChild(link);
        link.click();
        link.remove();
    };

    return (
        <div className="h-[70vh] overflow-y-auto" ref={containerRef}>
            <div className="pl-20 pr-20 flex justify-end pt-10  flex-col">
                {imagesUrl?.map((imgUri, index) =>
                    <div className="mt-8 self-end" key={index}>
                        <img onClick={() => downloadPicture(imgUri)} className="w-75 h-75 object-cover rounded" src={imgUri} />
                    </div>
                )}
                {generating &&
                    <div className="mt-8 self-end">
                        <img className="w-75 h-75 object-cover rounded" src={loading} />
                    </div>
                }
            </div>
        </div>

    );
}