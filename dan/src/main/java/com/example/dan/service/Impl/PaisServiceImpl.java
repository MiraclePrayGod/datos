package com.example.dan.service.Impl;

import java.util.List;
import java.util.Optional;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import com.example.dan.model.Pais;
import com.example.dan.repository.PaisRepository;
import com.example.dan.service.PaisService;

@Service
public class PaisServiceImpl implements PaisService {
    
    //Injectamos repository
    @Autowired
    private PaisRepository paisRepository;

    //Implementacion de los metodos del contrato
    @Override
    public Pais crearPais (Pais pais){
        return paisRepository.save(pais);
    }

    @Override
    public List<Pais> ObtenerPaises(){
        return paisRepository.findAll();
    }

    @Override
    public Optional<Pais> ObtenerPaisById (Long id){
        return paisRepository.findById(id);
    }
    @Override
    public Pais actualuizaPais(Long id, Pais pais){
        Pais p = paisRepository.findById(id)
                .orElseThrow(()->new RuntimeException("No se encontro el pais buscado con el id: "+ id));
        p.setNombre(pais.getNombre());
        p.setCapital(pais.getCapital());
        return paisRepository.save(p);
    }
    @Override
    public void eliminarPais(Long id){
        Pais pais = paisRepository.findById(id)
                .orElseThrow(()-> new RuntimeException("No se encontro pais con el id: "+ id));

         paisRepository.delete(pais);
    }


}
