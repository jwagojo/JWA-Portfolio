

function ProjectComponent({data}) {

    return (
        <a className="flex flex-col items-center gap-8 p-6 md:flex-row"
        href={data.link}
        target="_blank"
        rel="noopener noreferrer"
        >
            <div className={`w-64 max-w-full shrink-0 ${data.showFullImage ? 'lg:w-80' : ''}`}>
                <img
                    src={data.imageURL}
                    alt={data.imageAlt ?? data.name}
                    className={`block w-full rounded-lg ${data.showFullImage ? 'h-auto' : 'aspect-square object-cover'}`}
                />
            </div>
            <div className="flex-1">
                <h2 className="text-2xl font-bold mb-4 bg-white rounded-md text-black p-1 inline-block w-fit">{data.name}</h2>
                <h5 className="font-bold underline text-white">Overview:
                </h5>
                <p className="font-normal text-sm md:text-base text-muted-foreground text-white">
                        {data.overview}
                    </p>
                <h5 className="font-bold underline text-white">Tech Stack:
                </h5>
                <p className="font-normal text-sm md:text-base text-muted-foreground text-white">
                        {data.techstack}
                    </p>
                <h5 className="font-bold underline text-white">Details:
                </h5>
                <ul className="font-normal text-sm md:text-base text-muted-foreground text-white">
                        {data.details.map((item, index) => (
                        <li key={index}>- {item}</li>
                        ))}
                    </ul>
            </div>
        </a>
    );
}

export default ProjectComponent;
